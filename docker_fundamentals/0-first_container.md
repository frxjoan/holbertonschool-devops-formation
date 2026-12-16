## Commands used :

```
docker pull nginx
docker run -d --name test-web -p 8080:80 nginx
curl http://localhost:8080
docker ps
docker exec -it test-web sh
docker logs test-web
docker stop test-web
docker rm test-web
docker images
```

## Observations

First, I noticed that the image was still available after I removed the container with `docker rm`. This command removes the container, not the image it was created from. I ran the same commands twice and used `docker images` to check that the image was still there.

When I ran `curl http://localhost:8080`, it returned the HTML of the default Nginx page. I also opened the same address in my browser to see the rendered page. On my second attempt, I pasted the first five commands together and `curl` did not return the HTML. Nginx may not have been ready to accept connections yet.

Finally, I opened a shell inside the container to explore its filesystem. I ran `cat /usr/share/nginx/html/index.html` and found the same HTML that `curl` had returned on my first attempt. I also used `cat /etc/nginx/conf.d/default.conf` to inspect the default Nginx configuration.
