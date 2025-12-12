from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy.orm import DeclarativeBase
from google_trends.data_base.TrendingScraperDb import TrendingScraperDb

class TrendingDataModel(TrendingScraperDb):
    __tablename__ = "tranding_query"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    query_name: Mapped[str] = mapped_column(String(64))
    query_search_number: Mapped[int]
    trend_start_time: Mapped[int]
    time: Mapped[int] 

