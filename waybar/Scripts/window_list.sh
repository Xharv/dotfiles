#!/bin/bash

# Get the list of windows using hyprctl
hyprctl clients -j | jq -r '.[] | select(.mapped == true) | .class' | sort | uniq | tr '\n' ' '

