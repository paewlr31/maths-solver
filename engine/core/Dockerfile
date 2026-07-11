FROM python:3.11-slim

# Node.js dla OpenCode
RUN apt-get update -qq && apt-get install -y -qq curl && \
    curl -fsSL https://deb.nodesource.com/setup_22.x | bash - && \
    apt-get install -y -qq nodejs && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# OpenCode
RUN npm install -g opencode-ai

# Pliki engine
WORKDIR /workspace
COPY . .

# Zależności Python
RUN pip install --no-cache-dir sympy

# OpenCode config — użyj math-tutor jako domyślnego agenta
ENV OPENCODE_CONFIG_DIR=/workspace/.opencode

ENTRYPOINT ["opencode"]
