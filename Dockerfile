# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only

# Famedly's Synapse image with this repository's invite checker in place of the
# released one. Raise the base tag by hand when a newer Famedly Synapse is out.
ARG BASE=registry.famedly.net/docker-oss/synapse:v1.167.0_1-mod035
FROM ${BASE}
COPY pyproject.toml README.md /src/
COPY synapse_invite_checker /src/synapse_invite_checker
# --no-deps leaves Synapse and its libraries as the base image ships them;
# pip check fails the build if this checker needs something the base lacks.
RUN pip install --no-cache-dir --no-deps /src && pip check && rm -rf /src
