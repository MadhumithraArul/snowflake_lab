import streamlit as st
from snowflake.snowpark.context import get_active_session

st.title("Example Streamlit App :balloon:")
st.write(
    """to read sample data from snowflake_sample_data.tpch_sf1.lineitem
    """
)

session = get_active_session()

#  Create an example dataframe
#  Note: this is just some dummy data, but you can easily connect to your Snowflake data
#  It is also possible to query data using raw SQL using session.sql() e.g. session.sql("select * from table")
created_dataframe = session.sql("SELECT * FROM TEST_SCHEMA.TEST_TABLE")

queried_data = created_dataframe.to_pandas()


st.subheader("Sample Data from Snowflake")
st.dataframe(queried_data, use_container_width=True)
