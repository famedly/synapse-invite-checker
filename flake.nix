# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
{
  description = "Synapse Invite Checker";

  inputs = {
    famedly-engineering-standards.url = "github:famedly/engineering-standards";

    nixpkgs.follows = "famedly-engineering-standards/nixpkgs";
    flake-parts.follows = "famedly-engineering-standards/flake-parts";
  };

  outputs =
    { famedly-engineering-standards, flake-parts, ... }@inputs:
    flake-parts.lib.mkFlake { inherit inputs; } {
      imports = [ famedly-engineering-standards.flakeModules.default ];

      systems = famedly-engineering-standards.lib.famedlySystems;

      perSystem = { config, ... }: {
        # Specify a default devshell for the project; other options are
        # documented in the devshells section below.
        #
        # This is the devshell the standards assemble for *this* repository,
        # carrying the toolchain the configuration below asks for. Taking it
        # from the standards flake instead would get you the one that repository
        # uses on itself, which pins none of your tools.
        #
        devShells.default = config.devShells.standards;

        # gematik's requirements and what is generated from them are kept as
        # scripts/requirements writes them.
        treefmt.settings.global.excludes = [
          "docs/requirements/*"
          "scripts/requirements/generated/*"
          ".duvet/*"
        ];

        # Disable global .editorconfig settings.
        famedly.standards.editorconfig.enable = false;

        famedly.standards = {
          # Read module documentation for further details, but most
          # likely you want one of the following:
          #
          # dart.projects."." = { };                  # Flutter: { flutter = true; }
          python.projects."." = { };
        };
      };
    };
}
