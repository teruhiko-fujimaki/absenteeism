FROM nginx:alpine
COPY . /usr/share/nginx/html
CMD sed -i -e 's/80/'"$PORT"'/g' /etc/nginx/conf.d/default.conf && exec nginx -g 'daemon off;'
