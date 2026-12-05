output "network_name" {
  description = "Name of the created Docker network"
  value       = docker_network.sms.name
}

output "container_name" {
  description = "Name of the running container"
  value       = docker_container.web.name
}

output "access_url" {
  description = "URL to open in the browser"
  value       = "http://localhost:${var.external_port}"
}
