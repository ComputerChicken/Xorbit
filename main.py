import webview
import nmap
import subprocess
import os

nm = nmap.PortScanner()

class Api:
	def nmScan(self, r):
		print("Scanning")
		nm.scan(hosts=r, arguments="sn")
		returnHosts = []

		for host in nm.all_hosts():
			mac = ""

			if 'mac' in nm[host]['addresses']:
				mac = nm[host]['addresses']['mac']
			else:
				mac = "Unkown"

			returnHosts.append({"ip":host,"status":nm[host].state(),"hostname":nm[host].hostname(),"mac":mac})

		print(returnHosts)

		return returnHosts
	
	def runCmd(self, cmd: str):
		print(cmd)
		if(cmd.split()[0] == "cd" and len(cmd) > 2):
			os.chdir(cmd.split()[1])

		result = subprocess.check_output(
			cmd.split(),
			shell=True
		)

		return result.decode()

api = Api()

color = "#ff0"

hoverColor = "#550"

selectColor = "#aa0"

html = ""

with open("index.html") as f:
	html = f.read()

html = html.replace("#fff", color)
html = html.replace("#555", hoverColor)
html = html.replace("#aaa", selectColor)

webview.create_window("Xorbit", html=html, js_api=api)
webview.start(debug=True)