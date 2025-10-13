#!/bin/bash

# Configuration
CONTAINER_NAME="house-api-gm"
IMAGE_NAME="$1"  # Passed as argument
PORT=8001

echo "🚀 Starting deployment..."

# Stop and remove old container if exists
if [ "$(docker ps -aq -f name=$CONTAINER_NAME)" ]; then
    echo "📦 Stopping old container..."
    docker stop $CONTAINER_NAME
    docker rm $CONTAINER_NAME
fi

# Remove old images (keep last 2 versions)
echo "🧹 Cleaning up old images..."
docker image prune -af --filter "until=72h" || true

# Pull the latest image
echo "⬇️  Pulling new image: $IMAGE_NAME"
docker pull $IMAGE_NAME

# Run the new container
echo "▶️  Starting new container..."
docker run -d \
  -p $PORT:8000 \
  --name $CONTAINER_NAME \
  --restart unless-stopped \
  $IMAGE_NAME

# Check if container is running
if [ "$(docker ps -q -f name=$CONTAINER_NAME)" ]; then
    echo "✅ Deployment successful!"
    echo "🌐 API is running at: http://$(hostname -I | awk '{print $1}'):$PORT"
    docker logs --tail 20 $CONTAINER_NAME
else
    echo "❌ Deployment failed!"
    docker logs $CONTAINER_NAME
    exit 1
fi