#[ProjectName]/backend/myapp/xml_models/ArtifactEdition.py
from django.db import models



class Noun(models.Model):


    category = models.CharField(
        max_length=100,
        db_column="category",   # keeps the exact same column name as before
        db_index=True,
    )

    cat_ranking = models.IntegerField(null=True, blank=True)

    sub_category     = models.CharField(max_length=100, null=True, blank=True)
    sub_sub_category = models.CharField(max_length=100, null=True, blank=True)

    mother_language = models.CharField(max_length=500,null=True, blank=True)
    word_definition= models.CharField(max_length=500, null=True, blank=True)

    # Norwegian
    no_gender   = models.CharField(max_length=100, null=True, blank=True)
    no_cont     = models.CharField(max_length=100, null=True, blank=True)
    no_sg_indef = models.CharField(max_length=100, null=True, blank=True)
    no_sg_def   = models.CharField(max_length=100, null=True, blank=True)
    no_pl_indef = models.CharField(max_length=100, null=True, blank=True)
    no_pl_def   = models.CharField(max_length=100, null=True, blank=True)

    # English
    en_gender   = models.CharField(max_length=100, null=True, blank=True)
    en_cont     = models.CharField(max_length=100, null=True, blank=True)
    en_sg_indef = models.CharField(max_length=100, null=True, blank=True)
    en_sg_def   = models.CharField(max_length=100, null=True, blank=True)
    en_pl_indef = models.CharField(max_length=100, null=True, blank=True)
    en_pl_def   = models.CharField(max_length=100, null=True, blank=True)

    class Meta:

        indexes = [
            models.Index(fields=["mother_language"]),
            models.Index(fields=["no_sg_indef"]),
            models.Index(fields=["en_sg_indef"]),
        ]

    def __str__(self):
        return f"{self.mother_language} / {self.no_sg_indef or '-'} / {self.en_sg_indef or '-'}"
