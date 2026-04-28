#apps/accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class User(AbstractUser):
    uid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    role = models.CharField(max_length=20, choices=[('student','طالب'),('instructor','مدرب'),('admin','مدير')], default='student')
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)
    device_type = models.CharField(max_length=50, blank=True)
    network_type = models.CharField(max_length=20, blank=True)
    ks_coins = models.PositiveIntegerField(default=0)
    xp_points = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)

# apps/courses/models.py
class Course(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    title = models.CharField(max_length=200)
    title_en = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    category = models.CharField(max_length=50)
    level = models.CharField(max_length=20, choices=[('beginner','مبتدئ'),('intermediate','متوسط'),('advanced','محترف')])
    youtube_playlist_id = models.CharField(max_length=50, blank=True, help_text="معرف قائمة التشغيل")
    is_active = models.BooleanField(default=True)

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_id = models.CharField(max_length=50)
    content_text = models.TextField(blank=True)
    tips = models.JSONField(default=list, help_text="نصائح ذهبية")
    quiz_data = models.JSONField(default=dict, help_text="أسئلة وإجابات")
    duration = models.PositiveIntegerField(help_text="ثواني")
    order = models.PositiveIntegerField(default=0)
    is_free_trial = models.BooleanField(default=False)

# apps/subscriptions/models.py
class Subscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='subscription')
    plan = models.CharField(max_length=20, choices=[('free','مجاني'),('daily','يومي'),('weekly','أسبوعي'),('monthly','شهري'),('yearly','سنوي')], default='free')
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    transfer_ref = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

# apps/analytics/models.py
class UserProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    watched_seconds = models.PositiveIntegerField(default=0)
    completed = models.BooleanField(default=False)
    quiz_score = models.PositiveIntegerField(null=True, blank=True)

class TrackingLog(models.Model):
    session_id = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    ip_address = models.GenericIPAddressField()
    device = models.CharField(max_length=100)
    network = models.CharField(max_length=50)
    time_spent_seconds = models.PositiveIntegerField(default=0)
    data_consumed_mb = models.FloatField(default=0.0)
    pages_visited = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

class Leaderboard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    xp_points = models.PositiveIntegerField(default=0)
    ks_coins = models.PositiveIntegerField(default=0)
    rank = models.PositiveIntegerField(null=True)
    week_number = models.PositiveIntegerField()
    class Meta: unique_together = ('user', 'week_number')

# apps/community/models.py
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    file_attachment = models.FileField(upload_to='posts/', null=True, blank=True)
    likes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, null=True, blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class JobProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_public = models.BooleanField(default=False)
    skills = models.JSONField(default=list)
    portfolio_link = models.URLField(blank=True)
    cv_file = models.FileField(upload_to='cvs/', null=True, blank=True)
