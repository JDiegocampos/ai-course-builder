FROM php:8.2-apache

RUN a2enmod rewrite

# 1. Instalar dependencias y extensiones PHP (Añadimos exif)
RUN apt-get update && apt-get install -y \
    git \
    libzip-dev \
    libpng-dev \
    libicu-dev \
    libxml2-dev \
    curl \
    && docker-php-ext-install mysqli zip gd intl soap exif \
    && docker-php-ext-enable mysqli zip gd intl soap exif

# 1.5 Inyectar configuración personalizada de PHP para Moodle
RUN echo "max_input_vars = 5000" > /usr/local/etc/php/conf.d/moodle.ini

# 2. Clonar Moodle 4.4 Estable directamente desde GitHub
RUN rm -rf /var/www/html/* \
    && git clone --depth 1 -b MOODLE_404_STABLE https://github.com/moodle/moodle.git /var/www/html \
    && chown -R www-data:www-data /var/www/html

# 3. Crear y dar permisos a la carpeta de datos de Moodle
RUN mkdir -p /var/www/moodledata \
    && chown -R www-data:www-data /var/www/moodledata \
    && chmod -R 777 /var/www/moodledata