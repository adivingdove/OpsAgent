
# Stage 1: Build the Vue.js application
# Using a Node.js image as required for the project's dependencies and build process.
FROM node:lts-alpine as build-stage

# Set the working directory inside the container
WORKDIR /app

# Install git, which is required by some npm packages.
RUN apk add --no-cache git

# Copy package.json and package-lock.json to leverage Docker cache
# and install dependencies first.
COPY package*.json ./

# Install project dependencies
RUN npm install

# Copy the rest of the application source code
COPY . .

# Build the application for production.
# This is the "build for production environment" method mentioned in requirements.
RUN npm run build:prod

# Stage 2: Serve the built application with a lightweight Node.js static server
# Using a Node.js image again to adhere to the "Only use the image required" constraint.
FROM node:lts-alpine as production-stage

# Set the working directory
WORKDIR /app

# Install 'serve' globally, which is a simple static file serving tool for Node.js.
# This serves as the "simplest method" to run the built application.
RUN npm install -g serve

# Copy the built static files from the build-stage to the current stage
COPY --from=build-stage /app/dist /app/dist

# Expose the port that 'serve' will listen on (default for 'serve' is 3000)
EXPOSE 3000

# Command to run the 'serve' static server, serving files from the 'dist' directory
# '-s' for single-page application mode (fallback to index.html for unknown paths)
# '-l' to specify the listen port
CMD ["serve", "-s", "dist", "-l", "3000"]
