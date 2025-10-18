FROM node:20-alpine

WORKDIR /app

COPY package*.json ./

RUN npm install --include=dev

COPY . .

# use existent user (UID=1000)
RUN mkdir -p /app/node_modules && chown -R node:node /app
USER node

# EXPOSE 3000

# CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
#CMD ["npm", "run", "build"]

RUN npx vite build # builds app /uses vite local binary to avoid PATH issues
