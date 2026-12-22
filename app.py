import hashlib
import streamlit as st
from services.data_loader import load_dataset, profile_dataset
from services.column_mapper import (REQUIRED_FIELDS, OPTIONAL_FIELDS, suggest_column_mapping, validate_mapping, apply_column_mapping)
from services.data_validator import validate_dataset
from services.dashboard import render_dashboard

st.set_page_config(page_title='BizInsight AI', page_icon='📊', layout='wide')

RESULT_KEYS = ('column_mapping', 'standardized_data', 'validated_data', 'validation_report', 'ai_insights')

def invalidate_results():
    for key in RESULT_KEYS:
        st.session_state.pop(key, None)

def clear_dataset():
    invalidate_results()
    for key in ('file_id', 'raw_data', 'file_name', 'draft_mapping'):
        st.session_state.pop(key, None)
    st.session_state['upload_version'] = st.session_state.get('upload_version', 0) + 1

st.sidebar.title('BizInsight AI')
page = st.sidebar.radio('Navigation', ['Data Manager', 'Dashboard', 'AI Insights', 'Ask Your Data'])

if page == 'Data Manager':
    st.title('Data Management')
    st.caption('Upload, inspect and prepare your business dataset.')
    st.button('Clear dataset', on_click=clear_dataset)
    uploaded_file = st.file_uploader('Upload Your Business Data', type=['csv', 'xlsx'], key=f"upload_{st.session_state.get('upload_version', 0)}")
    if uploaded_file is not None:
        file_id = hashlib.sha256(uploaded_file.name.encode() + b'\x00' + uploaded_file.getvalue()).hexdigest()
        if file_id != st.session_state.get('file_id'):
            invalidate_results()
            for key in ('raw_data', 'file_id', 'file_name', 'draft_mapping'):
                st.session_state.pop(key, None)
            try:
                df = load_dataset(uploaded_file)
            except Exception as exc:
                st.error(f'Unable to load dataset: {exc}')
            else:
                st.session_state.update(raw_data=df, file_id=file_id, file_name=uploaded_file.name)
    if 'raw_data' not in st.session_state:
        st.info('Upload a CSV or Excel file to get started.')
    else:
        df = st.session_state['raw_data']
        file_id = st.session_state['file_id']
        profile = profile_dataset(df)
        st.success(f"Dataset loaded: {st.session_state['file_name']}")
        st.subheader('Dataset Overview')
        for col, (label, key) in zip(st.columns(4), [('Total Rows','total_rows'), ('Total Columns','total_columns'), ('Missing Values','missing_values'), ('Duplicate Rows','duplicate_rows')]):
            col.metric(label, profile[key])
        st.subheader('Dataset Preview')
        st.dataframe(df.head(10))
        with st.expander('Column Information'):
            st.write(profile['data_types'])
        st.divider()
        st.subheader('Column Mapping')
        columns = df.columns.tolist()
        options = [None] + columns
        defaults = st.session_state.get('draft_mapping', suggest_column_mapping(columns))
        mapping = {}
        for field in REQUIRED_FIELDS + OPTIONAL_FIELDS:
            label = field.replace('_', ' ').title() + (' *' if field in REQUIRED_FIELDS else ' (Optional)')
            mapping[field] = st.selectbox(label, options, index=options.index(defaults.get(field)), format_func=lambda v: '-- Select Column --' if v is None else v, key=f"mapping_{st.session_state.get('upload_version', 0)}_{file_id}_{field}")
        st.session_state['draft_mapping'] = mapping.copy()
        if 'column_mapping' in st.session_state and mapping != st.session_state['column_mapping']:
            invalidate_results()
            st.info('Mapping changed. Confirm and validate again.')
        st.caption('* Mandatory fields')
        if st.button('Confirm Mapping and Validate', type='primary'):
            invalidate_results()
            errors = validate_mapping(mapping, columns)
            if errors:
                for error in errors:
                    st.error(error)
            else:
                try:
                    standardized = apply_column_mapping(df, mapping)
                    report = validate_dataset(standardized)
                except Exception as exc:
                    st.error(f'Validation could not complete: {exc}')
                else:
                    st.session_state.update(column_mapping=mapping.copy(), standardized_data=standardized, validation_report=report)
                    if report['is_valid']:
                        st.session_state['validated_data'] = report['cleaned_data']
        if 'validation_report' in st.session_state:
            report = st.session_state['validation_report']
            st.subheader('Standardized Dataset Preview')
            st.dataframe(st.session_state['standardized_data'].head(10))
            st.subheader('Data Quality Report')
            for col, (label, value) in zip(st.columns(4), [('Records', report['total_records']), ('Critical issues', len(report['errors'])), ('Warnings', len(report['warnings'])), ('Potential duplicates', report['duplicate_rows'])]):
                col.metric(label, value)
            for message in report['errors']:
                st.error(message)
            for message in report['warnings']:
                st.warning(message)
            for message in report['information']:
                st.info(message)
            if not report['is_valid']:
                st.error('Validation failed. Correct the data or mapping before proceeding.')
            elif report['warnings']:
                st.warning('Passed with warnings. Review issues before using analytics.')
            else:
                st.success('Validation passed. Dataset ready for analytics.')
            if report['is_valid']:
                st.caption('Select Dashboard in the sidebar to explore your business analytics.')
else:
    if page != 'Dashboard':
        st.title(page)
    if 'validated_data' not in st.session_state:
        st.warning('Upload and validate a dataset in Data Manager first.')
    elif page == 'Dashboard':
        validation_report = st.session_state.get('validation_report') or {}
        render_dashboard(
            st.session_state['validated_data'],
            validation_report.get('unavailable_metrics', []),
        )
    else:
        st.info('Validated dataset is ready. This module is planned for Day 4.')
