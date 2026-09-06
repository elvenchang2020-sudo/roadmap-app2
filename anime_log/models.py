from django.db import models
from django.conf import settings
from django.utils import timezone

# DB中所有Anime按Episode储存管理，只有Admin才可以更新
class Anime(models.Model):
    class Status(models.TextChoices):
        ONGOING = "ONGOING", "Ongoing"
        FINISHED = "FINISHED", "Finished"

    # id会由django自动添加

    title = models.CharField(
        max_length=100,
        verbose_name="Title",
    )

    season = models.PositiveIntegerField(
        verbose_name="Season",
    )

    synopsis = models.TextField(
        blank=True,
        verbose_name="Synopsis",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ONGOING,
        verbose_name="Status",
    )

    poster = models.ImageField(
        upload_to="anime_posters/",
        blank=True,
        null=True,
        verbose_name="Poster",
    )

    def __str__(self):
        return f"{self.title} Season {self.season}"

    class Meta:
        ordering = ["title", "season"]
        # constraints为数据库约束，这里为数据库做出了唯一性（Unique）的约束，保证不会出现重复数据
        constraints = [
            models.UniqueConstraint(
                fields = ["title", "season"],
                name = "unique_anime_title_season"
            )
        ]


# 为每一部Anime添加详细信息，
class Episode(models.Model):
    #与Anime进行连接，展示更详细的每一集的信息
    anime = models.ForeignKey(
        Anime,
        on_delete=models.CASCADE, # 删除Anime的时候，所有相关的Episode信息也全部删除
        related_name="episodes",
    )

    number = models.PositiveIntegerField(
        verbose_name="Episode Number",
    )

    duration = models.PositiveIntegerField(
        verbose_name="Duration in Minutes",
    )

    class Meta:
        ordering = ["number"]
        constraints = [
            models.UniqueConstraint(
                fields=["anime", "number"],
                name="unique_episode_number_per_anime",
            )
        ]

    def __str__(self):
        return (f"{self.anime.title} "
                f"Season {self.anime.season} " 
                f"Episode {self.number }")

# 创建用户观看记录表
class ViewingHistory(models.Model):
    class Meta:
        ordering = ["-watched_at"]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = "viewing_history",
    )

    episode = models.ForeignKey(
        Episode,
        on_delete = models.PROTECT,
        related_name = "viewing_history"
    )

    watched_at = models.DateTimeField(
        default = timezone.now,
        verbose_name = "Watched at"
    )

    def __str__(self):
        return f"{self.user.username} - {self.episode}"
