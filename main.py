from pyspark.sql import SparkSession

from library.config import get_spark_app_config
from library.logger import Log4J

if __name__=='__main__':
    conf = get_spark_app_config()
    spark = SparkSession.builder.config(conf=conf).getOrCreate()
    logger = Log4J(spark)
    spark.stop()