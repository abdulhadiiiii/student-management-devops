variable "docker_host" {
  description = "Docker daemon socket Terraform connects to"
  type        = string
  default     = "unix:///var/run/docker.sock"
}

variable "network_name" {
  description = "Name of the Docker network to create"
  type        = string
  default     = "sms-tf-network"
}

variable "container_name" {
  description = "Name of the web server container"
  type        = string
  default     = "sms-tf-web"
}

variable "image_name" {
  description = "Docker image used for the web server"
  type        = string
  default     = "nginx:alpine"
}

variable "external_port" {
  description = "Host port mapped to the container's port 80"
  type        = number
  default     = 8081
}
