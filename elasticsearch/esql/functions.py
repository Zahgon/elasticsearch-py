
import json
from typing import Any

from ..dsl.document_base import InstrumentedExpression
from ..esql.esql import ESQLBase, ExpressionType


def _render(v: Any) -> str:
    return (
        json.dumps(v)
        if not isinstance(v, InstrumentedExpression)
        else ESQLBase._format_expr(v)
    )


def abs(number: ExpressionType) -> InstrumentedExpression:
    pass


def absent(field: ExpressionType) -> InstrumentedExpression:
    pass


def absent_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def acos(number: ExpressionType) -> InstrumentedExpression:
    pass


def acosh(number: ExpressionType) -> InstrumentedExpression:
    pass


def all_first(value: ExpressionType, sort: ExpressionType) -> InstrumentedExpression:
    pass


def all_last(value: ExpressionType, sort: ExpressionType) -> InstrumentedExpression:
    pass


def asin(number: ExpressionType) -> InstrumentedExpression:
    pass


def asinh(number: ExpressionType) -> InstrumentedExpression:
    pass


def atan(number: ExpressionType) -> InstrumentedExpression:
    pass


def atan2(
    y_coordinate: ExpressionType, x_coordinate: ExpressionType
) -> InstrumentedExpression:
    pass


def atanh(number: ExpressionType) -> InstrumentedExpression:
    pass


def avg(number: ExpressionType) -> InstrumentedExpression:
    pass


def avg_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def bit_length(string: ExpressionType) -> InstrumentedExpression:
    pass


def bucket(
    field: ExpressionType,
    buckets: ExpressionType,
    from_: ExpressionType,
    to: ExpressionType,
) -> InstrumentedExpression:
    pass


def byte_length(string: ExpressionType) -> InstrumentedExpression:
    pass


def case(*conditions: ExpressionType) -> InstrumentedExpression:
    pass


def categorize(
    field: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def cbrt(number: ExpressionType) -> InstrumentedExpression:
    pass


def ceil(number: ExpressionType) -> InstrumentedExpression:
    pass


def chicken(
    text: ExpressionType, style: ExpressionType = None, width: ExpressionType = None
) -> InstrumentedExpression:
    pass


def chunk(
    field: ExpressionType, chunking_settings: ExpressionType = None
) -> InstrumentedExpression:
    pass


def cidr_match(ip: ExpressionType, block_x: ExpressionType) -> InstrumentedExpression:
    pass


def clamp(
    field: ExpressionType, min: ExpressionType, max: ExpressionType
) -> InstrumentedExpression:
    pass


def clamp_max(field: ExpressionType, max: ExpressionType) -> InstrumentedExpression:
    pass


def clamp_min(field: ExpressionType, min: ExpressionType) -> InstrumentedExpression:
    pass


def coalesce(first: ExpressionType, rest: ExpressionType) -> InstrumentedExpression:
    pass


def concat(*strings: ExpressionType) -> InstrumentedExpression:
    pass


def contains(
    string: ExpressionType, substring: ExpressionType
) -> InstrumentedExpression:
    pass


def copy_sign(
    magnitude: ExpressionType, sign: ExpressionType
) -> InstrumentedExpression:
    pass


def cos(angle: ExpressionType) -> InstrumentedExpression:
    pass


def cosh(number: ExpressionType) -> InstrumentedExpression:
    pass


def count(field: ExpressionType) -> InstrumentedExpression:
    pass


def count_distinct(
    field: ExpressionType, precision: ExpressionType
) -> InstrumentedExpression:
    pass


def count_distinct_over_time(
    field: ExpressionType, precision: ExpressionType
) -> InstrumentedExpression:
    pass


def count_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def date_diff(
    unit: ExpressionType, start_timestamp: ExpressionType, end_timestamp: ExpressionType
) -> InstrumentedExpression:
    pass


def date_extract(
    date_part: ExpressionType, date: ExpressionType
) -> InstrumentedExpression:
    pass


def date_format(
    date: ExpressionType,
    date_format: ExpressionType = None,
) -> InstrumentedExpression:
    pass


def date_parse(
    date_pattern: ExpressionType,
    date_string: ExpressionType,
    options: ExpressionType = None,
) -> InstrumentedExpression:
    pass


def date_trunc(
    interval: ExpressionType, date: ExpressionType
) -> InstrumentedExpression:
    pass


def day_name(date: ExpressionType) -> InstrumentedExpression:
    pass


def decay(
    value: ExpressionType,
    origin: ExpressionType,
    scale: ExpressionType,
    options: ExpressionType = None,
) -> InstrumentedExpression:
    pass


def delta(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def deriv(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def e() -> InstrumentedExpression:
    pass


def earliest(field: ExpressionType) -> InstrumentedExpression:
    pass


def ends_with(str: ExpressionType, suffix: ExpressionType) -> InstrumentedExpression:
    pass


def exp(number: ExpressionType) -> InstrumentedExpression:
    pass


def first(field: ExpressionType, sort_field: ExpressionType) -> InstrumentedExpression:
    pass


def first_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def floor(number: ExpressionType) -> InstrumentedExpression:
    pass


def from_base64(string: ExpressionType) -> InstrumentedExpression:
    pass


def greatest(first: ExpressionType, rest: ExpressionType) -> InstrumentedExpression:
    pass


def hash(algorithm: ExpressionType, input: ExpressionType) -> InstrumentedExpression:
    pass


def hypot(number1: ExpressionType, number2: ExpressionType) -> InstrumentedExpression:
    pass


def idelta(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def increase(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def ip_prefix(
    ip: ExpressionType,
    prefix_length_v4: ExpressionType,
    prefix_length_v6: ExpressionType,
) -> InstrumentedExpression:
    pass


def irate(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def json_extract(
    string: ExpressionType, path: ExpressionType
) -> InstrumentedExpression:
    pass


def knn(
    field: ExpressionType, query: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def kql(
    query: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def last(field: ExpressionType, sort_field: ExpressionType) -> InstrumentedExpression:
    pass


def last_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def latest(field: ExpressionType) -> InstrumentedExpression:
    pass


def least(first: ExpressionType, rest: ExpressionType) -> InstrumentedExpression:
    pass


def left(string: ExpressionType, length: ExpressionType) -> InstrumentedExpression:
    pass


def length(string: ExpressionType) -> InstrumentedExpression:
    pass


def locate(
    string: ExpressionType, substring: ExpressionType, start: ExpressionType
) -> InstrumentedExpression:
    pass


def log(base: ExpressionType, number: ExpressionType) -> InstrumentedExpression:
    pass


def log10(number: ExpressionType) -> InstrumentedExpression:
    pass


def ltrim(string: ExpressionType) -> InstrumentedExpression:
    pass


def match(
    field: ExpressionType, query: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    """Use `MATCH` to perform a match query on the specified field. Using
    `MATCH` is equivalent to using the `match` query in the Elasticsearch Query DSL.

    :param field: Field that the query will target.
    :param query: Value to find in the provided field.
    :param options: (Optional) Match additional options as function named parameters.
    """
    if options is not None:
        return InstrumentedExpression(
            f"MATCH({_render(field)}, {_render(query)}, {_render(options)})"
        )
    else:
        return InstrumentedExpression(f"MATCH({_render(field)}, {_render(query)})")


def match_phrase(
    field: ExpressionType, query: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def max(field: ExpressionType) -> InstrumentedExpression:
    pass


def max_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def md5(input: ExpressionType) -> InstrumentedExpression:
    """Computes the MD5 hash of the input (if the MD5 hash is available on the JVM).

    :param input: Input to hash.
    """
    return InstrumentedExpression(f"MD5({_render(input)})")


def median(number: ExpressionType) -> InstrumentedExpression:
    pass


def median_absolute_deviation(number: ExpressionType) -> InstrumentedExpression:
    pass


def min(field: ExpressionType) -> InstrumentedExpression:
    pass


def min_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def month_name(date: ExpressionType) -> InstrumentedExpression:
    pass


def multi_match(
    query: ExpressionType, *fields: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def mv_append(field1: ExpressionType, field2: ExpressionType) -> InstrumentedExpression:
    pass


def mv_avg(number: ExpressionType) -> InstrumentedExpression:
    pass


def mv_concat(string: ExpressionType, delim: ExpressionType) -> InstrumentedExpression:
    pass


def mv_contains(
    superset: ExpressionType, subset: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_count(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_dedupe(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_difference(
    field1: ExpressionType, field2: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_first(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_intersection(
    field1: ExpressionType, field2: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_intersects(
    field1: ExpressionType, field2: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_last(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_max(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_median(number: ExpressionType) -> InstrumentedExpression:
    pass


def mv_median_absolute_deviation(number: ExpressionType) -> InstrumentedExpression:
    pass


def mv_min(field: ExpressionType) -> InstrumentedExpression:
    pass


def mv_percentile(
    number: ExpressionType, percentile: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_pseries_weighted_sum(
    number: ExpressionType, p: ExpressionType
) -> InstrumentedExpression:
    pass


def mv_slice(
    field: ExpressionType, start: ExpressionType, end: ExpressionType = None
) -> InstrumentedExpression:
    pass


def mv_sort(field: ExpressionType, order: ExpressionType) -> InstrumentedExpression:
    pass


def mv_sum(number: ExpressionType) -> InstrumentedExpression:
    pass


def mv_union(field1: ExpressionType, field2: ExpressionType) -> InstrumentedExpression:
    pass


def mv_zip(
    string1: ExpressionType, string2: ExpressionType, delim: ExpressionType = None
) -> InstrumentedExpression:
    pass


def network_direction(
    source_ip: ExpressionType,
    destination_ip: ExpressionType,
    internal_networks: ExpressionType,
) -> InstrumentedExpression:
    pass


def now() -> InstrumentedExpression:
    """Returns current date and time."""
    return InstrumentedExpression("NOW()")


def percentile(
    number: ExpressionType, percentile: ExpressionType
) -> InstrumentedExpression:
    pass


def percentile_over_time(
    field: ExpressionType, percentile: ExpressionType
) -> InstrumentedExpression:
    pass


def pi() -> InstrumentedExpression:
    pass


def pow(base: ExpressionType, exponent: ExpressionType) -> InstrumentedExpression:
    pass


def present(field: ExpressionType) -> InstrumentedExpression:
    pass


def present_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def qstr(
    query: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def rate(field: ExpressionType, window: ExpressionType) -> InstrumentedExpression:
    pass


def repeat(string: ExpressionType, number: ExpressionType) -> InstrumentedExpression:
    pass


def replace(
    string: ExpressionType, regex: ExpressionType, new_string: ExpressionType
) -> InstrumentedExpression:
    """The function substitutes in the string `str` any match of the regular
    expression `regex` with the replacement string `newStr`.

    :param string: String expression.
    :param regex: Regular expression.
    :param new_string: Replacement string.
    """
    return InstrumentedExpression(
        f"REPLACE({_render(string)}, {_render(regex)}, {_render(new_string)})"
    )


def reverse(str: ExpressionType) -> InstrumentedExpression:
    pass


def right(string: ExpressionType, length: ExpressionType) -> InstrumentedExpression:
    pass


def round(
    number: ExpressionType, decimals: ExpressionType = None
) -> InstrumentedExpression:
    pass


def round_to(field: ExpressionType, points: ExpressionType) -> InstrumentedExpression:
    pass


def rtrim(string: ExpressionType) -> InstrumentedExpression:
    pass


def sample(field: ExpressionType, limit: ExpressionType) -> InstrumentedExpression:
    pass


def scalb(d: ExpressionType, scale_factor: ExpressionType) -> InstrumentedExpression:
    pass


def score(query: ExpressionType) -> InstrumentedExpression:
    pass


def sha1(input: ExpressionType) -> InstrumentedExpression:
    pass


def sha256(input: ExpressionType) -> InstrumentedExpression:
    pass


def signum(number: ExpressionType) -> InstrumentedExpression:
    pass


def sin(angle: ExpressionType) -> InstrumentedExpression:
    pass


def sinh(number: ExpressionType) -> InstrumentedExpression:
    pass


def space(number: ExpressionType) -> InstrumentedExpression:
    pass


def sparkline(
    field: ExpressionType,
    key: ExpressionType,
    buckets: ExpressionType,
    from_: ExpressionType,
    to: ExpressionType,
) -> InstrumentedExpression:
    pass


def split(string: ExpressionType, delim: ExpressionType) -> InstrumentedExpression:
    """Split a single valued string into multiple strings.

    :param string: String expression. If `null`, the function returns `null`.
    :param delim: Delimiter. Only single byte delimiters are currently supported.
    """
    return InstrumentedExpression(f"SPLIT({_render(string)}, {_render(delim)})")


def sqrt(number: ExpressionType) -> InstrumentedExpression:
    pass


def st_buffer(
    geometry: ExpressionType, distance: ExpressionType
) -> InstrumentedExpression:
    pass


def st_centroid_agg(field: ExpressionType) -> InstrumentedExpression:
    pass


def st_contains(
    geom_a: ExpressionType, geom_b: ExpressionType
) -> InstrumentedExpression:
    pass


def st_dimension(geometry: ExpressionType) -> InstrumentedExpression:
    pass


def st_disjoint(
    geom_a: ExpressionType, geom_b: ExpressionType
) -> InstrumentedExpression:
    pass


def st_distance(
    geom_a: ExpressionType, geom_b: ExpressionType
) -> InstrumentedExpression:
    pass


def st_envelope(geometry: ExpressionType) -> InstrumentedExpression:
    pass


def st_extent_agg(field: ExpressionType) -> InstrumentedExpression:
    pass


def st_geohash(
    geometry: ExpressionType, precision: ExpressionType, bounds: ExpressionType = None
) -> InstrumentedExpression:
    pass


def st_geohash_to_long(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_geohash_to_string(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_geohex(
    geometry: ExpressionType, precision: ExpressionType, bounds: ExpressionType = None
) -> InstrumentedExpression:
    pass


def st_geohex_to_long(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_geohex_to_string(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_geometrytype(geometry: ExpressionType) -> InstrumentedExpression:
    pass


def st_geotile(
    geometry: ExpressionType, precision: ExpressionType, bounds: ExpressionType = None
) -> InstrumentedExpression:
    pass


def st_geotile_to_long(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_geotile_to_string(grid_id: ExpressionType) -> InstrumentedExpression:
    pass


def st_intersects(
    geom_a: ExpressionType, geom_b: ExpressionType
) -> InstrumentedExpression:
    pass


def st_isempty(geometry: ExpressionType) -> InstrumentedExpression:
    pass


def st_npoints(geometry: ExpressionType) -> InstrumentedExpression:
    pass


def st_simplify(
    geometry: ExpressionType, tolerance: ExpressionType
) -> InstrumentedExpression:
    pass


def st_simplifypreservetopology(
    geometry: ExpressionType, tolerance: ExpressionType
) -> InstrumentedExpression:
    pass


def st_within(geom_a: ExpressionType, geom_b: ExpressionType) -> InstrumentedExpression:
    pass


def st_x(point: ExpressionType) -> InstrumentedExpression:
    pass


def st_xmax(point: ExpressionType) -> InstrumentedExpression:
    pass


def st_xmin(point: ExpressionType) -> InstrumentedExpression:
    pass


def st_y(point: ExpressionType) -> InstrumentedExpression:
    pass


def st_ymax(point: ExpressionType) -> InstrumentedExpression:
    pass


def st_ymin(point: ExpressionType) -> InstrumentedExpression:
    pass


def starts_with(str: ExpressionType, prefix: ExpressionType) -> InstrumentedExpression:
    pass


def std_dev(number: ExpressionType) -> InstrumentedExpression:
    pass


def stddev_over_time(
    field: ExpressionType, window: ExpressionType
) -> InstrumentedExpression:
    pass


def substring(
    string: ExpressionType, start: ExpressionType, length: ExpressionType = None
) -> InstrumentedExpression:
    pass


def sum(number: ExpressionType) -> InstrumentedExpression:
    pass


def sum_over_time(
    field: ExpressionType, window: ExpressionType = None
) -> InstrumentedExpression:
    pass


def tan(angle: ExpressionType) -> InstrumentedExpression:
    pass


def tanh(number: ExpressionType) -> InstrumentedExpression:
    pass


def tau() -> InstrumentedExpression:
    pass


def tbucket(
    buckets: ExpressionType, from_: ExpressionType, to: ExpressionType
) -> InstrumentedExpression:
    pass


def term(field: ExpressionType, query: ExpressionType) -> InstrumentedExpression:
    pass


def text_embedding(
    text: ExpressionType, inference_id: ExpressionType
) -> InstrumentedExpression:
    pass


def to_aggregate_metric_double(number: ExpressionType) -> InstrumentedExpression:
    pass


def to_base64(string: ExpressionType) -> InstrumentedExpression:
    pass


def to_boolean(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_cartesianpoint(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_cartesianshape(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_date_nanos(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_dateperiod(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_datetime(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_degrees(number: ExpressionType) -> InstrumentedExpression:
    pass


def to_dense_vector(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_double(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_exponential_histogram(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_geohash(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_geohex(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_geopoint(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_geoshape(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_geotile(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_integer(
    field: ExpressionType, base: ExpressionType = None
) -> InstrumentedExpression:
    pass


def to_ip(
    field: ExpressionType, options: ExpressionType = None
) -> InstrumentedExpression:
    pass


def to_long(
    field: ExpressionType, base: ExpressionType = None
) -> InstrumentedExpression:
    pass


def to_lower(str: ExpressionType) -> InstrumentedExpression:
    pass


def to_radians(number: ExpressionType) -> InstrumentedExpression:
    pass


def to_string(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_tdigest(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_timeduration(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_unsigned_long(field: ExpressionType) -> InstrumentedExpression:
    pass


def to_upper(str: ExpressionType) -> InstrumentedExpression:
    pass


def to_version(field: ExpressionType) -> InstrumentedExpression:
    pass


def top(
    field: ExpressionType,
    limit: ExpressionType,
    order: ExpressionType,
    output_field: ExpressionType = None,
) -> InstrumentedExpression:
    pass


def top_snippets(
    field: ExpressionType, query: ExpressionType, options: ExpressionType
) -> InstrumentedExpression:
    pass


def trange(
    start_time_or_offset: ExpressionType, end_time: ExpressionType
) -> InstrumentedExpression:
    pass


def trim(string: ExpressionType) -> InstrumentedExpression:
    pass


def url_decode(string: ExpressionType) -> InstrumentedExpression:
    pass


def url_encode(string: ExpressionType) -> InstrumentedExpression:
    pass


def url_encode_component(string: ExpressionType) -> InstrumentedExpression:
    pass


def v_cosine(left: ExpressionType, right: ExpressionType) -> InstrumentedExpression:
    pass


def v_dot_product(
    left: ExpressionType, right: ExpressionType
) -> InstrumentedExpression:
    pass


def v_hamming(left: ExpressionType, right: ExpressionType) -> InstrumentedExpression:
    pass


def v_l1_norm(left: ExpressionType, right: ExpressionType) -> InstrumentedExpression:
    pass


def v_l2_norm(left: ExpressionType, right: ExpressionType) -> InstrumentedExpression:
    pass


def v_magnitude(input: ExpressionType) -> InstrumentedExpression:
    pass


def values(field: ExpressionType) -> InstrumentedExpression:
    """Returns unique (deduplicated) values as a multivalued field. The order
    of the returned values isn’t guaranteed. If you need the values returned in
    order use `MV_SORT`.

    :param field:
    """
    return InstrumentedExpression(f"VALUES({_render(field)})")


def variance(number: ExpressionType) -> InstrumentedExpression:
    pass


def variance_over_time(
    field: ExpressionType, window: ExpressionType
) -> InstrumentedExpression:
    pass


def weighted_avg(
    number: ExpressionType, weight: ExpressionType
) -> InstrumentedExpression:
    pass
