import cherrypy
class WebApp():
    @cherrypy.expose
    def index(self):
        return "Hello <b>World</b>!"

cherrypy.quickstart(WebApp())