# docker-bake.hcl
# Docker Bake configuration for buxfer-sync

# Variables from environment
variable "VERSION" {
  default = "latest"
}

variable "REGISTRY" {
  default = "ghcr.io"
}

variable "IMAGE_NAME" {
  default = "calebsargeant/buxfer-sync"
}

variable "REPO_NAME" {
  default = "buxfer-sync"
}

variable "PLATFORMS" {
  default = "linux/amd64,linux/arm64"
}

# Default target group
group "default" {
  targets = ["buxfer-sync"]
}

# Main build target
target "buxfer-sync" {
  context    = "."
  dockerfile = "Dockerfile"

  # Multi-platform support
  platforms = split(",", PLATFORMS)

  # Tags with multiple versions
  tags = [
    "${REGISTRY}/${IMAGE_NAME}:${VERSION}",
    "${REGISTRY}/${IMAGE_NAME}:latest",
  ]

  # Labels for metadata
  labels = {
    "org.opencontainers.image.source"      = "https://github.com/CalebSargeant/${REPO_NAME}"
    "org.opencontainers.image.repo"        = "${REPO_NAME}"
    "org.opencontainers.image.version"     = "${VERSION}"
    "org.opencontainers.image.created"     = timestamp()
    "org.opencontainers.image.description" = "Buxfer Sync Automation - Automated bank account syncing"
  }

  # Build arguments
  args = {
    VERSION               = "${VERSION}"
    BUILDKIT_INLINE_CACHE = "1"  # Enable inline cache
  }

  # Cache configuration
  cache-from = [
    "type=registry,ref=${REGISTRY}/${IMAGE_NAME}:buildcache",
  ]

  cache-to = [
    "type=inline",
  ]

  # Output configuration
  output = ["type=image,push=true"]
}

# Group for building all services
group "all" {
  targets = ["buxfer-sync"]
}
