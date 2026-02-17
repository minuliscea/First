from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from sales.config.ConfigStore import *
from sales.functions import *

def default_sales_person(spark: SparkSession) -> DataFrame:
    return spark.read.table("`workspace`.`default`.`sales_person`")
