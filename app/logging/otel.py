from opentelemetry import trace

from opentelemetry.sdk.trace import TracerProvider

from opentelemetry.sdk.trace.export import BatchSpanProcessor

from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor


def configure_otel(app):

    provider = TracerProvider()

    trace.set_tracer_provider(provider)


    FastAPIInstrumentor.instrument_app(app)