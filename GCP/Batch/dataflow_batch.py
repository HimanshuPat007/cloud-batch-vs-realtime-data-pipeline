import apache_beam as beam

with beam.Pipeline() as pipeline:
    (
        pipeline
        | "Read CSV" >> beam.io.ReadFromText(
            "gs://your-bucket/raw/events.csv",
            skip_header_lines=1
        )
        | "Write Output" >> beam.io.WriteToText(
            "gs://your-bucket/processed/events"
        )
    )
