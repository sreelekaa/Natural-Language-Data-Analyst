
import streamlit as st
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

@st.cache_resource
def get_engine():

    database_url = URL.create(
        drivername="postgresql+psycopg",
        username=st.secrets["DB_USER"],
        password=st.secrets["DB_PASSWORD"],
        host=st.secrets["DB_HOST"],
        port=int(st.secrets["DB_PORT"]),
        database=st.secrets["DB_NAME"],
    )

    return create_engine(
        database_url,
        pool_pre_ping=True,
        pool_size=2,
        max_overflow=3,
        connect_args={
            "sslmode": "require",
            "connect_timeout": 15
        }
    )

engine = get_engine()
