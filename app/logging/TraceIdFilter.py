import logging
from opentelemetry.trace import get_current_span

class TraceIdFilter(logging.Filter):

    def filter(self, record):

        span = get_current_span()

        context = span.get_span_context()

        if context.is_valid:

            record.trace_id = format(context.trace_id, "032x")

            record.span_id = format(context.span_id, "016x")

        else:

            record.trace_id = "-"

            record.span_id = "-"

        return True


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s traceId=%(trace_id)s spanId=%(span_id)s %(message)s"
)

logger = logging.getLogger()

logger.addFilter(TraceIdFilter())