app_name = "techsarena_branding"
app_title = "Techs Arena Branding"
app_publisher = "Techs Arena"
app_description = "White-label branding for Techs Arena"
app_email = "noreply@techsarena.co"
app_license = "mit"

# White-label defaults (login page & apps screen fall back to these before the
# admin uploads a real logo via Techsarena Branding Settings).
app_logo_url = "/assets/techsarena_branding/images/ta_logo.svg"

# Re-apply branding on install and on every migrate.
after_install = "techsarena_branding.branding.apply_branding"
after_migrate = "techsarena_branding.branding.apply_branding"

# Expose the brand name to the client.
boot_session = "techsarena_branding.branding.boot_session"

# Hide residual Frappe footer signatures + render the developer credit on desk
# and web (login) pages.
app_include_css = "/assets/techsarena_branding/css/branding.css"
web_include_css = "/assets/techsarena_branding/css/branding.css"
app_include_js = "/assets/techsarena_branding/js/dev_credit.js"
web_include_js = "/assets/techsarena_branding/js/dev_credit.js"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "techsarena_branding",
# 		"logo": "/assets/techsarena_branding/logo.png",
# 		"title": "Techs Arena Branding",
# 		"route": "/techsarena_branding",
# 		"has_permission": "techsarena_branding.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/techsarena_branding/css/techsarena_branding.css"
# app_include_js = "/assets/techsarena_branding/js/techsarena_branding.js"

# include js, css files in header of web template
# web_include_css = "/assets/techsarena_branding/css/techsarena_branding.css"
# web_include_js = "/assets/techsarena_branding/js/techsarena_branding.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "techsarena_branding/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "techsarena_branding/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "techsarena_branding.utils.jinja_methods",
# 	"filters": "techsarena_branding.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "techsarena_branding.install.before_install"
# after_install = "techsarena_branding.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "techsarena_branding.uninstall.before_uninstall"
# after_uninstall = "techsarena_branding.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "techsarena_branding.utils.before_app_install"
# after_app_install = "techsarena_branding.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "techsarena_branding.utils.before_app_uninstall"
# after_app_uninstall = "techsarena_branding.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "techsarena_branding.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"techsarena_branding.tasks.all"
# 	],
# 	"daily": [
# 		"techsarena_branding.tasks.daily"
# 	],
# 	"hourly": [
# 		"techsarena_branding.tasks.hourly"
# 	],
# 	"weekly": [
# 		"techsarena_branding.tasks.weekly"
# 	],
# 	"monthly": [
# 		"techsarena_branding.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "techsarena_branding.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "techsarena_branding.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "techsarena_branding.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["techsarena_branding.utils.before_request"]
# after_request = ["techsarena_branding.utils.after_request"]

# Job Events
# ----------
# before_job = ["techsarena_branding.utils.before_job"]
# after_job = ["techsarena_branding.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"techsarena_branding.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

