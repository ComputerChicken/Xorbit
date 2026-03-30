import webview
import nmap
import subprocess
import os
import psutil
import cpuinfo

cpu_info = cpuinfo.get_cpu_info()
processor_name = cpu_info.get('brand_raw', 'Unknown Processor')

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

	def getCPUStats(self):
		return {"percent":psutil.cpu_percent(interval=1),"cores":psutil.cpu_count(),"name":processor_name}
	
	def getRAMStats(self):
		memory = psutil.virtual_memory()
		return {"total":round(memory.total / (1024**3), 2),"used":round(memory.used / (1024**3), 2),"percent":memory.percent}

api = Api()

color = "#f00"

hoverColor = "#500"

selectColor = "#a00"

html = ""

with open("index.html") as f:
	html = f.read()

html = html.replace("#fff", color)
html = html.replace("#555", hoverColor)
html = html.replace("#aaa", selectColor)

webview.create_window("Xorbit", html=html, js_api=api)
webview.start(debug=True)