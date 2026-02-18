from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from ab_test.config.ConfigStore import *
from ab_test.functions import *
from prophecy.utils import *
from ab_test.graph import *

def pipeline(spark: SparkSession) -> None:
    df_default_products = default_products(spark)
    df_Ab_test = Ab_test(spark)
    df_default_sales = default_sales(spark)
    df_join_dataframes = join_dataframes(spark, df_default_sales, df_default_products)

def main():
    spark = SparkSession.builder.enableHiveSupport().appName("Ab_test").getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/Ab_test")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/Ab_test", config = Config)(pipeline)

if __name__ == "__main__":
    main()
