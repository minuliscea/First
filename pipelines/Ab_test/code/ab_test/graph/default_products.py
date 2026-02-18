from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from ab_test.config.ConfigStore import *
from ab_test.functions import *

def default_products(spark: SparkSession) -> DataFrame:
    import pandas as pd
    import numpy as np

    def convert_pandas_columns(pandas_df: pd.DataFrame, schema: StructType=None) -> pd.DataFrame:

        if schema is None:

            # Convert all columns to string
            for col in pandas_df.columns:
                pandas_df[col] = pandas_df[col].astype(str)

            return pandas_df

        for field in schema.fields:
            col_name = field.name

            if col_name in pandas_df.columns:
                spark_type = field.dataType

                if isinstance(spark_type, StringType):
                    pandas_df[col_name] = pandas_df[col_name].astype(str)
                elif isinstance(spark_type, IntegerType):
                    pandas_df[col_name] = pd.to_numeric(pandas_df[col_name], errors = "coerce").astype("Int64")
                elif isinstance(spark_type, DoubleType):
                    pandas_df[col_name] = pd.to_numeric(pandas_df[col_name], errors = "coerce")
                elif isinstance(spark_type, DateType):
                    pandas_df[col_name] = pd.to_datetime(pandas_df[col_name], errors = "coerce").dt.date
                elif isinstance(spark_type, TimestampType):
                    pandas_df[col_name] = pd.to_datetime(pandas_df[col_name], errors = "coerce")
                elif isinstance(spark_type, BooleanType):
                    pandas_df[col_name] = pandas_df[col_name]\
                                              .map(
                                                lambda x: True if str(x).strip().lower() in ["true", "1", "yes"] else False if (
                                                  str(x).strip().lower()
                                                  in ["false", "0", "no"]
                                                ) else np\
                                                  .nan
                                              )\
                                              .astype("boolean")

        return pandas_df

    import pandas as pd
    import os
    import glob
    kwargs = {}
    matching_files = glob.glob("/Volumes/workspace/default/defaultvolume/uc_volume/products.xlsx", recursive = True)

    def is_databricks_fuse_mounted(spark: SparkSession) -> bool:
        return os.path.exists("/dbfs/") or os.path.exists("/Volumes/")

    if not is_databricks_fuse_mounted(spark):
        try:
            from prophecy.utils.databricks_utils import (
                dbfs_glob,
                copy_from_dbfs_to_local,
                is_dbfs_or_volumes_path
            )
        except ImportError:
            raise RuntimeError(
                "You need to upgrade prophecy-python-libs to >= 2.1.5 to use Xlsx source with Databricks Serverless environment."
            )

    if (
        not matching_files
        and not is_databricks_fuse_mounted(spark)
        and is_dbfs_or_volumes_path(
          "/Volumes/workspace/default/defaultvolume/uc_volume/products.xlsx",
          spark
        )
    ):
        dbfs_matched_files = dbfs_glob("/Volumes/workspace/default/defaultvolume/uc_volume/products.xlsx")
        matching_files = copy_from_dbfs_to_local(dbfs_matched_files)

    if not matching_files:
        raise ValueError("No file(s) found matching the specified name/pattern")

    dfs = []

    for file_path in matching_files:
        df = pd.read_excel(file_path, **kwargs)
        dfs.append(df)

    pandasDf = pd.concat(dfs, ignore_index = True)
    spark.conf.set("spark.sql.execution.arrow.pyspark.enabled", "false")
    pandasDf = convert_pandas_columns(pandasDf, None)
    spark.conf.set("spark.sql.execution.arrow.pyspark.enabled", "true")

    return spark.createDataFrame(pandasDf)
