# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only

# Famedly's Synapse image with this repository's invite checker in place of the
# released one. Raise the base tag by hand when a newer Famedly Synapse is out.
ARG BASE=registry.famedly.net/docker-oss/synapse:v1.167.0_1-mod035
FROM ${BASE}
# Famedly Control's module from its branch next, which reads `token_file` and
# `host`; the base ships the released one, under the same version number, so
# pip replaces it only when forced. Raise the commit by hand.
# shortcut: a second module from next in this repository's image, until both release from next and the base ships them
ARG FAMEDLY_CONTROL_SYNAPSE=fb2f0055ac1810b876205a579a9b33f5a9e6241a
COPY pyproject.toml README.md /src/
COPY synapse_invite_checker /src/synapse_invite_checker
# --no-deps leaves Synapse and its libraries as the base image ships them;
# pip check fails the build if a module needs something the base lacks.
RUN pip install --no-cache-dir --no-deps --force-reinstall /src \
    https://github.com/famedly/famedly-control-synapse/archive/${FAMEDLY_CONTROL_SYNAPSE}.tar.gz \
    && pip check && rm -rf /src
