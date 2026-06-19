from django.conf.urls import url
from django.contrib import admin
from django.contrib.auth import views as auth_views
# from FMT.subscriptions.views import subscription_signup, subscription_unsubscribe
from . import views

app_name = 'Personnel'

urlpatterns = [

    url(r'^admin/', admin.site.urls),
    url(r'^$', views.home, name='home'),
    # url(r'^api/barchart/data$', views.BarChartData.as_view()),
    # url(r'^api/piechart/data$', views.PieChartData.as_view()),
    # url(r'^results$', views.results, {'template_name': 'Personnel/results.html'}, name='results'),
    # url(r'^sign_up/$', subscription_signup, name="subscription_sign_up"),
    # url(r'^unsubscribe/$', subscription_unsubscribe,  name="subscription_unsubscribe"),
    # url(r'^subscribe/$', views.subscribe, name='subscribe'),
    # url(r'^subscribe/confirm/$', views.subscribe_confirmation, name='subscribe_confirmation'),
    # url(r'^unsubscribe/$', views.unsubscribe, name='unsubscribe'),
    url(r'^imagery_data/$', auth_views.LoginView.as_view(template_name='Personnel/imagery_data.html'), name='imagery_data'),
    url(r'^login/$', auth_views.LoginView.as_view(template_name='Personnel/login.html'), name='login'),
    url(r'^logout/$', auth_views.LogoutView.as_view(template_name='Personnel/logout.html'), name='logout'),
    url(r'^profile/$', views.profile, name='profile'),
    url(r'^view_map/$', views.view_map, name='view_map'),
    url(r'^Activities/$', views.activities_stat, name='activities_stat'),
    url(r'^profile/edit/$', views.edit_profile, name='edit_profile'),
    url(r'^edit_profile/$', views.edit_profile, name='edit_profile'),
    url(r'^reset-password/$', auth_views.PasswordResetView.as_view(template_name='Personnel/reset_password.html', success_url='Personnel:password_reset_done', email_template_name='Personnel/reset_password_email.html'), name="reset_password"),
    url(r'^reset-password/done/$', auth_views.PasswordResetDoneView.as_view(template_name='Personnel/reset_password_done.html'), name='password_reset_done'),

    url(r'^reset-password/confirm/(?P<uidb64>[0-9A-Za-z]+)-(?P<token>.+)/$', auth_views.PasswordResetConfirmView.as_view(template_name='Personnel/reset_password_confirm.html', success_url='Personnel:password_reset_complete'), name='password_reset_confirm'),

    url(r'^reset-password/complete/$', auth_views.PasswordResetCompleteView.as_view(template_name='Personnel/reset_password_complete.html'), name="password_reset_complete"),

]
