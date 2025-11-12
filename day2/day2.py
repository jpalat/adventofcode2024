def load_data(filename):
	reportdata = open(filename)
	reports = []
	for linedata in reportdata:
		line = []
		report = linedata.strip().split(' ')
		for item in report:
			line.append(int(item))

		print(line)
		reports.append(line)
		print(reports)
	return reports

def check(report):
	#  safe = 1; unsafe = 0
	status = 1  
	direction = 0
	for i in range(1, len(report)):
		trend = 0
		current = report[i]
		last = report[i - 1]
		delta = current - last
		if abs(delta) > 3:
			return 0
		if delta == 0:
			return 0
		if delta > 0:
			trend = 1
		else:
			trend = -1
		if direction ==0:
			direction = trend
		elif trend != direction:
			return 0

	return status
			
def check_reports(reports):
	safe_sum = 0
	for report in reports:
		status = check(report)
		safe_sum = safe_sum + status
		print(status, safe_sum)
	return safe_sum



def main():
	reports = load_data("input.txt")
	print(check_reports(reports))

if __name__ == '__main__':
	main()


