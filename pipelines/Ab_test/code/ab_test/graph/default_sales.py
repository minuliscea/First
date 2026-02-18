from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from ab_test.config.ConfigStore import *
from ab_test.functions import *

def default_sales(spark: SparkSession) -> DataFrame:
    return spark.read.table("`workspace`.`schema1`.`sales`")
