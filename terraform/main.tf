# Resource 1: image
resource "docker_image" "web" {
  name         = var.image_name
  keep_locally = true
}

# Resource 2: isolated network
resource "docker_network" "sms" {
  name = var.network_name
}

# Resource 3: web server container attached to the network
resource "docker_container" "web" {
  name  = var.container_name
  image = docker_image.web.image_id

  networks_advanced {
    name = docker_network.sms.name
  }

  ports {
    internal = 80
    external = var.external_port
  }

  upload {
    file    = "/usr/share/nginx/html/index.html"
    content = <<-HTML
      <html><body style="font-family:sans-serif;text-align:center;margin-top:15%">
        <h1>Student Management System</h1>
        <p>Infrastructure provisioned with Terraform (Docker provider).</p>
      </body></html>
    HTML
  }
}
