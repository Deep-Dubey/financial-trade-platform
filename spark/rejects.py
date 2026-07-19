from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    lit,
    current_timestamp
)


class RejectHandler:

    @staticmethod
    def add_reason(
        df: DataFrame,
        reason: str
    ) -> DataFrame:

        return (
            df
            .withColumn(
                "reject_reason",
                lit(reason)
            )
            .withColumn(
                "rejected_at",
                current_timestamp()
            )
        )

    @staticmethod
    def merge_rejects(
        reject_list
    ) -> DataFrame:

        final_df = reject_list[0]

        for df in reject_list[1:]:

            final_df = final_df.unionByName(df)

        return final_df

    @staticmethod
    def write_rejects(
        reject_df,
        output_path
    ):

        (
            reject_df.write
            .mode("overwrite")
            .parquet(output_path)
        )