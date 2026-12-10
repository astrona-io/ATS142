# Install On Debian And Ubuntu

Debian and Ubuntu are among the most common Linux systems on servers and laptops. Both ship Podman in their main package archives, usually an older version than Fedora. This module installs Podman on Ubuntu, checks the two details that most often break rootless containers there, and then shows how other distributions install Podman.

## What you will learn

After this module, you can:

- install Podman on Ubuntu or Debian with `apt-get` and check the installed version;
- explain which packages `apt-get` installs as recommended packages, and why `passt` matters;
- check and add subordinate user and group ID ranges, and make Podman use them;
- name the install command for Fedora, Debian, Ubuntu, openSUSE, Arch Linux and Alpine Linux, and check the version a distribution ships.

## How the module is laid out

You start with **Install Podman On Ubuntu**, where you install the package, check `passt` and the subordinate ID ranges, and run a first container. A graded lab follows right after it. **Other Distributions** then lists the install command and the shipped version for the common Linux distributions.

## Before you start

You should be able to open a terminal, run commands with `sudo` and read a text file with `cat` or `grep`.

## Your playground

Your playground is an Ubuntu 24.04 LTS virtual machine. You are logged in as `student`, a normal user who may use `sudo`. Podman is not installed yet, and the package lists are up to date. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
