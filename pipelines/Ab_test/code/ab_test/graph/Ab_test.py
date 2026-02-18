from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from ab_test.config.ConfigStore import *
from ab_test.functions import *

def Ab_test(spark: SparkSession) -> DataFrame:
    return spark.read\
        .format("xml")\
        .option("rowTag", "1")\
        .load("/Volumes/workspace/default/defaultvolume/uc_volume/AbInitio_sample.xml")
