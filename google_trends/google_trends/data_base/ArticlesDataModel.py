from sqlalchemy import ForeignKey
from sqlalchemy import String, Text

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy.orm import DeclarativeBase
from google_trends.data_base.TrendingScraperDb import TrendingScraperDb

class ArticlesDataModel(TrendingScraperDb):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    queryId: Mapped[int] = mapped_column(ForeignKey("tranding_query.id"))
    articleBody: Mapped[str]  = mapped_column(Text)
