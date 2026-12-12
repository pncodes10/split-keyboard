FROM kicad/kicad:9.0
USER root
COPY jre.tgz /tmp/jre.tgz
RUN mkdir -p /opt/jre && tar -xzf /tmp/jre.tgz -C /opt/jre --strip-components=1 && rm /tmp/jre.tgz
COPY pydeps /opt/pydeps
COPY src /opt/kicad-claude-mcp
COPY freerouting.jar /opt/kicad-claude-mcp/third_party/freerouting.jar
ENV PATH=/opt/jre/bin:$PATH PYTHONPATH=/opt/kicad-claude-mcp/src:/opt/pydeps FREEROUTING_JAR=/opt/kicad-claude-mcp/third_party/freerouting.jar KICAD_PYTHON=/usr/bin/python3 HOME=/tmp/home
RUN mkdir -p /tmp/home && chmod 777 /tmp/home
WORKDIR /opt/kicad-claude-mcp
CMD ["python3", "server.py"]
