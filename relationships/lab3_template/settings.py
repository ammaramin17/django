# PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'mssql',
        'NAME': 'dbAmmar',
        'HOST': 'AMMAR-ASUS\\SQLEXPRESS',
        'PORT': '',
        'OPTIONS': {
            'DRIVER': 'ODBC Driver 17 for SQL Server', # Adjust version as needed
            'Trusted_Connection': 'Yes',
        },
    }
}

INSTALLED_APPS = (
    'related_objects',
)

SECRET_KEY = 'SECRET KEY for this Django Project'
