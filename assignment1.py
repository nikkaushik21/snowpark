import os
import time
import snowflake.snowpark.functions
from snowflake.snowpark.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    DateType,
)
from snowflake.snowpark import Session
from snowflake.snowpark.functions import col

connection_parameters = {"account":"YHLWQDO-PP58866",
"user":"nikhilkaushik",
"password": "Greaternoida@2024",
"role":"ACCOUNTADMIN",
"warehouse":"COMPUTE_WH",
"database":"USER$NIKHILKAUSHIK",
"schema":"PUBLIC"
}

session = Session.builder.configs(connection_parameters).create()
session.sql("USE WAREHOUSE COMPUTE_WH").collect()

#step 2
# test = session.create_dataframe([1, 2, 3, 4], schema=["a"])
# test.show()
# type(test)
# #step 3
# test = session.create_dataframe([[1, 2 ,3, 4],[5, 6,7, 8]], schema=["a","b","c","d"])
# test.show() 
# #sep 4
# test = session.create_dataframe([[1,2],[3,4],[None,6]], schema=["a","b"])
# test.show()
#assigment 2 
schema = StructType([StructField("name", StringType()),
StructField("salary",  IntegerType()),
StructField("DOj",  DateType())])
test = session.create_dataframe([["John", "100","2016-01-01"],["Sam", "200","2017-01-01"]], schema=schema)
test.show()