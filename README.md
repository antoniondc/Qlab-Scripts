<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <img src=".github/assets/banner-light.svg" width="100%" alt="QLab Advanced Scripts — AppleScript tools for show control">
</picture>

[![QLab 4 and 5](https://img.shields.io/badge/QLab-4%20%26%205-2057db?labelColor=172033)](https://antoniondc.github.io/Qlab-Scripts/docs/Compatibility/)
[![macOS AppleScript](https://img.shields.io/badge/macOS-AppleScript-2057db?labelColor=172033)](https://antoniondc.github.io/Qlab-Scripts/docs/Installation/)
[![MIT License](https://img.shields.io/badge/License-MIT-2057db?labelColor=172033)](LICENSE)
[![Website deployment](https://github.com/antoniondc/Qlab-Scripts/actions/workflows/pages.yml/badge.svg)](https://github.com/antoniondc/Qlab-Scripts/actions/workflows/pages.yml)

**[Documentation](https://antoniondc.github.io/Qlab-Scripts/)** · **[Documentação em português](https://antoniondc.github.io/Qlab-Scripts/pt/)** · **[Script catalog](https://antoniondc.github.io/Qlab-Scripts/docs/Scripts/)** · **[Source code](Scripts/)**

## Introduction

I started by using scripts other people had shared for Figure 53’s **QLab**. Before long, I was adapting them to the way I program shows. Eventually, I started writing my own to take care of the tasks I kept repeating.

I use some of these scripts every day to nudge audio levels, create fades and build MIDI cues that recall scenes on a mixing console. Others come out once per show, like the script that builds a set of line-check cues.

A few, including **Choose Desk to Program** and **Speaker Polarity Check**, assume you’re using my workspace template. If your setup is different, they may still give you a starting point for your own scripts.

Whenever I adapt a public script, I credit the original author in the `@source` tag in the file header.

Special thanks to @Mic_Pol and [@bsmith96](https://github.com/bsmith96/Qlab-Scripts).

## Create your first fade

A *Recall* is a QLab Script Cue that passes settings to an installed AppleScript. Try **Add Cue - Fade Out** in a rehearsal workspace.

1. [Install the scripts](https://antoniondc.github.io/Qlab-Scripts/docs/Installation/) and [import the Recall](https://antoniondc.github.io/Qlab-Scripts/docs/Installation/#embedded-recalls-in-qlab) or use a [workspace template](Templates/) that includes it.
2. In **Edit Mode**, select one Audio cue with a file attached.
3. Press the [keyboard shortcut](https://antoniondc.github.io/Qlab-Scripts/docs/Templates/#keyboard-shortcuts-and-triggers) for **Add Cue - Fade Out** and accept **6 seconds**.

You should see a new Fade cue targeting the selected Audio cue. Playback stays stopped. [See the steps with screenshots](https://antoniondc.github.io/Qlab-Scripts/docs/Quick-Start/).

## Find a tool

| I want to… | Guides and files |
| --- | --- |
| Find a script for my QLab version | [Compatibility](https://antoniondc.github.io/Qlab-Scripts/docs/Compatibility/) · [QLab 5](Scripts/V5/) · [QLab 4](Scripts/V4/) · [QLab 3](Scripts/V3/) |
| Set up a workspace | [Templates](https://antoniondc.github.io/Qlab-Scripts/docs/Templates/) · [Customize a Recall](https://antoniondc.github.io/Qlab-Scripts/docs/Recalls/#customize-a-preset) · [Edit and Show Mode](https://antoniondc.github.io/Qlab-Scripts/docs/Recalls/#edit-and-show-mode) |
| Update scripts in an existing show | [Scripts Manager](https://antoniondc.github.io/Qlab-Scripts/docs/Manager/) · [Update a show](https://antoniondc.github.io/Qlab-Scripts/docs/Installation/#update-a-show) · [Recovery](https://antoniondc.github.io/Qlab-Scripts/docs/Recovery/) |
| Follow a show in a browser | [QLab Remote](https://antoniondc.github.io/Qlab-Scripts/docs/Remote/) |
| Record rehearsal timing | [Show Logger](https://antoniondc.github.io/Qlab-Scripts/docs/Show-Logger/) |
| Convert a copy of a workspace between versions | [QLab Exchange](https://antoniondc.github.io/Qlab-Scripts/docs/Exchange/) |

## Download and contribute

[Download source ZIP](https://github.com/antoniondc/Qlab-Scripts/archive/refs/heads/master.zip) · [Changelog](CHANGELOG.md) · [Wiki](https://github.com/antoniondc/Qlab-Scripts/wiki)

To add a script, start with [Your first script](https://antoniondc.github.io/Qlab-Scripts/docs/First-Script/), then review the [architecture](https://antoniondc.github.io/Qlab-Scripts/docs/Architecture/) and [coding standards](https://antoniondc.github.io/Qlab-Scripts/docs/Coding-Standards/).

## License

Released under the [MIT License](LICENSE). Third-party components retain their own license terms.
