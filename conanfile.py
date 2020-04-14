from conans import ConanFile, CMake, tools


class LightGBMConan(ConanFile):
    name = "lightgbm"

    version = "2.3.1"
    description = "LightGBM C library"
    homepage = "https://github.com/microsoft/LightGBM"
    license = "https://github.com/microsoft/LightGBM/blob/master/LICENSE"
    exports = ["LICENSE"]
    url = "https://github.com/microsoft/LightGBM"
    settings = "os", "compiler", "build_type", "arch"
    generators = "cmake"
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}
    folder_name = "LightGBM-%s" % version

    def source(self):
        tools.get(f"{self.homepage}/archive/v{self.version}.zip")

    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.configure(source_folder=self.folder_name)
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        self.cpp_info.libs.extend(tools.collect_libs(self))
