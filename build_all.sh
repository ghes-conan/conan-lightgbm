#!/usr/bin/env bash

set -e
set -u

name="lightgbm"
version="2.3.1"

user="vatic"
channel="testing"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

conan user -c
conan user -r=conan-vatic -p vatic devtools
rm -rf ~/.conan/data/${name}
conan create . ${user}/${channel} --profile=gcc -s build_type=Release --build missing --build ${package}
conan create . ${user}/${channel} --profile=gcc -s build_type=Debug --build missing --build ${package}
conan search ${package}
conan upload -r=conan-vatic --all ${package}
