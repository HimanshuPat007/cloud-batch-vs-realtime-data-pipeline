import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions

options = PipelineOptions(streaming=True)

with beam.Pipeline(options=options) as pipeline:
    (
        pipeline
        | "Read PubSub" >> beam.io.ReadFromPubSub(
            subscription="projects/project-id/subscriptions/event-sub"
        )
        | "Write Output" >> beam.io.WriteToText(
            "gs://your-bucket/streaming/output"
        )
    )
