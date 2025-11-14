import paramiko
import time
import csv

class ServerAutomation:
    def __init__(self, servers, username, password, retries=3, backoff=2):
        self.servers = servers
        self.username = username
        self.password = password
        self.retries = retries
        self.backoff = backoff

    def run_command(self, server, command):
        """Run a command on a remote server with retries."""
        for attempt in range(1, self.retries + 1):
            try:
                client = paramiko.SSHClient()
                client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                client.connect(server, username=self.username, password=self.password, timeout=10)

                stdin, stdout, stderr = client.exec_command(command)
                output = stdout.read().decode().strip()
                error = stderr.read().decode().strip()
                client.close()

                if error:
                    raise Exception(error)

                return output
            except Exception as e:
                print(f"[{server}] Attempt {attempt} failed: {e}")
                time.sleep(self.backoff ** attempt)
        return None

    def collect_uptime(self):
        """Collect uptime for all servers and return results."""
        results = []
        for server in self.servers:
            uptime = self.run_command(server, "uptime")
            status = "SUCCESS" if uptime else "FAILED"
            results.append({"server": server, "uptime": uptime, "status": status})
        return results

    def export_to_csv(self, results, filename="server_report.csv"):
        """Export results to CSV."""
        with open(filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["server", "uptime", "status"])
            writer.writeheader()
            writer.writerows(results)
        print(f"✅ Report saved as {filename}")


if __name__ == "__main__":
    servers = ["192.168.1.10", "192.168.1.11"]
    automation = ServerAutomation(servers, username="user", password="password")
    results = automation.collect_uptime()
    automation.export_to_csv(results)
