
from datetime import timedelta

from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float64, Int64
from feast.value_type import ValueType


# 1. Define customer entity
customer = Entity(
    name="customer",
    join_keys=["CustomerID"],
    value_type=ValueType.STRING,
)


# 2. Define the source containing customer features
customer_source = FileSource(
    name="customer_features_source",
    path="../../data/processed/customer_features.parquet",
    timestamp_field="event_timestamp",
)


# 3. Define the customer feature view
customer_feature_view = FeatureView(
    name="customer_features",
    entities=[customer],
    ttl=timedelta(days=365),
    schema=[
        Field(name="Recency", dtype=Int64),
        Field(name="Frequency", dtype=Int64),
        Field(name="Monetary", dtype=Float64),
        Field(name="AvgQuantity", dtype=Float64),
        Field(name="ProductDiversity", dtype=Int64),
        Field(name="AvgOrderValue", dtype=Float64),
    ],
    source=customer_source,
)
