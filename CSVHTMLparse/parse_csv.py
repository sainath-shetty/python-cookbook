import csv

html_output = ""
infos = []

with open('CSVHTMLparse/test.csv','r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for line in csv_reader:
        infos.append(f"{line['name']} {line['address']}")
print(infos)
html_output += f"<html> <p> There are currently {len(infos)} entries.</p>"
# print(html_output)
html_output += "\n<ul>"
for info in infos:
    html_output += f"\n\t<li>{info}</li>"
html_output += "\n</ul>\n</html>"
print(html_output)

with open('CSVHTMLparse/test.html','w') as html_file:
    html_file.write(html_output)
