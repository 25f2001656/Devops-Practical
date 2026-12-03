from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
	return """
	<!DOCTYPE html>
	<html>
	<head>
	<title>My Website</title>
	</head>
	<body bgcolor = "black" text ="yellow" > Welcome to my website
	<p> This is just the beginning</p>
	</body>
	</html>
	"""

if __name__ == "__main__":
	app.run(host = "0.0.0.0", port = 5000)
	