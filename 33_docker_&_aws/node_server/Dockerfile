FROM node:20-alpine

WORKDIR /testapp

COPY package*.json ./
RUN npm ci --omit=dev

COPY . .

EXPOSE 5050

CMD ["node", "app.js"]