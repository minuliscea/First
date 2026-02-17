from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from sales.config.ConfigStore import *
from sales.functions import *
from prophecy.utils import *
from sales.graph import *

def pipeline(spark: SparkSession) -> None:
    df_default_sales = default_sales(spark)
    df_cleanup = cleanup(spark, df_default_sales)
    df_default_geo = default_geo(spark)
    df_sumAmount = sumAmount(spark, df_cleanup)
    df_byDate = byDate(spark, df_sumAmount)
    df_default_sales_person = default_sales_person(spark)
    df_default_products = default_products(spark)

def main():
    spark = SparkSession.builder.enableHiveSupport().appName("sales").getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/sales")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/sales", config = Config)(pipeline)

if __name__ == "__main__":
    main()
