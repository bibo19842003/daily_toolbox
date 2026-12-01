from django.db import models


class Category(models.Model):
    """链接分类，sort 控制大类显示顺序"""

    name = models.CharField("分类名", max_length=50, unique=True)
    sort = models.IntegerField("排序", default=0)

    class Meta:
        ordering = ["sort", "id"]
        verbose_name = "链接分类"
        verbose_name_plural = "链接分类"

    def __str__(self):
        return self.name


class Link(models.Model):
    """常用链接：分类 / 名称 / 地址，sort 控制分类内条目顺序"""

    category = models.CharField("分类", max_length=50)
    name = models.CharField("名称", max_length=100)
    url = models.CharField("地址", max_length=500)
    sort = models.IntegerField("排序", default=0)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        ordering = ["category", "sort", "id"]
        verbose_name = "常用链接"
        verbose_name_plural = "常用链接"

    def __str__(self):
        return f"[{self.category}] {self.name}"


class Todo(models.Model):
    """待办任务：任务名称 + 描述/进展/规划/备注等字段"""

    title = models.CharField("任务名称", max_length=200)
    description = models.TextField("任务描述", blank=True, default="")
    progress = models.TextField("当前进展", blank=True, default="")
    plan = models.TextField("未来规划", blank=True, default="")
    note = models.TextField("备注", blank=True, default="")
    done = models.BooleanField("已完成", default=False)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    done_at = models.DateTimeField("完成时间", null=True, blank=True)

    class Meta:
        ordering = ["done", "-created_at"]
        verbose_name = "待办任务"
        verbose_name_plural = "待办任务"

    def __str__(self):
        return self.title


class Knowledge(models.Model):
    """知识记录词条：分类 + 词条名，同一词条可多次追加学习记录"""

    category = models.CharField("分类", max_length=50)
    title = models.CharField("词条名称", max_length=200)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("最近更新", auto_now=True)

    class Meta:
        ordering = ["category", "-updated_at", "-id"]
        verbose_name = "知识词条"
        verbose_name_plural = "知识词条"

    def __str__(self):
        return f"[{self.category}] {self.title}"


class KnowledgeRecord(models.Model):
    """词条下的单次学习记录（追加式）"""

    knowledge = models.ForeignKey(
        Knowledge, on_delete=models.CASCADE, related_name="records")
    content = models.TextField("内容")
    created_at = models.DateTimeField("记录时间", auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        verbose_name = "学习记录"
        verbose_name_plural = "学习记录"

    def __str__(self):
        return f"{self.knowledge.title} #{self.pk}"
