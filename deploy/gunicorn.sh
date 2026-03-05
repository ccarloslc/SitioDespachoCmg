#!/bin/bash

NAME="despacho"
DJANGODIR=$(dirname $(cd `dirname $0` && pwd))
SOCKFILE=/tmp/gunicorn-despacho.sock
LOGDIR=/var/log/gunicorn.log
USER=infdespcmg
GROUP=infdespcmg
NUM_WORKERS=5
DJANGO_WSGI_MODULE=DespachoCmg.wsgi
rm -frv $SOCKFILE
echo $DJANGODIR
cd $DJANGODIR

exec /home/infdespcmg/.virtualenvs/vdespacho/bin/gunicorn ${DJANGO_WSGI_MODULE}:application \
  --name $NAME \
  --workers $NUM_WORKERS \
  --user=$USER --group=$GROUP \
  --bind=unix:$SOCKFILE \
  --log-level=debug \
  --log-file=$LOGDIR \
  --limit-request-line=8190
