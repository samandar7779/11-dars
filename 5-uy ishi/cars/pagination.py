from rest_framework.pagination import (
    PageNumberPagination,
    LimitOffsetPagination,
    CursorPagination
)


class MyPageNumberPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_size"
    max_page_size = 20


class MyLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 20


class MyCursorPagination(CursorPagination):
    page_size = 5
    ordering = "id"