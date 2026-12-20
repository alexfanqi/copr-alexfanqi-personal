# Match the LLVM major used by the pinned CIRCT submodule.
%global circt_llvm21 1.126.0
%global circt_llvm22 1.139.0
# 1.154.0 includes the MLIRDLTIDialect link fix from llvm/circt#10756.
%global circt_llvm23 1.154.0
%if 0%{?fedora} == 43
%global llvm_major 21
%global circt_version %{circt_llvm21}
%global circt_source 2
%elif 0%{?fedora} == 44
%global llvm_major 22
%global circt_version %{circt_llvm22}
%global circt_source 1
%else
%global llvm_major 23
%global circt_version %{circt_llvm23}
%global circt_source 0
%endif

%define with_ortool 0
%define unified_build 0
%define with_python 0

Name:           circt
Version:        %{circt_version}
Release:        %autorelease
Source0:        https://github.com/llvm/circt/archive/refs/tags/firtool-%{circt_llvm23}.tar.gz
Source1:        https://github.com/llvm/circt/archive/refs/tags/firtool-%{circt_llvm22}.tar.gz
Source2:        https://github.com/llvm/circt/archive/refs/tags/firtool-%{circt_llvm21}.tar.gz
Summary:        Circuit IR Compilers and Tools
License:        Apache-2.0 WITH LLVM-exception

URL:            https://circt.llvm.org
# hack to work around https://github.com/llvm/llvm-project/issues/68546
Patch0:         https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/circt-install-dir.patch
Patch2:         https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/circt-lsp-server-no-lto.patch

BuildRequires:  cmake gcc-c++ capnproto
BuildRequires:  zlib-devel ncurses-devel z3-devel
BuildRequires:  libffi-devel
BuildRequires:  capnproto-devel clang-tools-extra
BuildRequires:  python3-lit >= %{llvm_major}
%if %{unified_build}
BuildRequires: git
%else
BuildRequires:  (mlir-devel >= %{llvm_major} with mlir-devel < %{expr:%{llvm_major} + 1})
BuildRequires:  (llvm-devel >= %{llvm_major} with llvm-devel < %{expr:%{llvm_major} + 1})
%endif
%if %{with_python}
BuildRequires:  python3-devel
BuildRequires:  python3-devel
BuildRequires:  python3-numpy
BuildRequires:  python3-pybind11
BuildRequires:  python3-pyyaml
%endif
%if %{with_ortool}
BuildRequires:  or-tools-devel
%endif
Recommends: verilator iverilog yosys

%global debug_package %{nil}
%global __cmake_in_source_build 0

%description
"CIRCT" stands for "Circuit IR Compilers and Tools".

%package        devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%if %{with_python}
%package        python3
Summary:        Python files for %{name}
Requires:       %{name} = %{version}-%{release}

%description    python3
This package contains python files for %{name}.
%endif


%prep
%if %{unified_build}
%setup -q -T -c -n %{name}
git clone --depth 1 -b firtool-%{version} https://github.com/llvm/circt.git .
git submodule update --init llvm
%else
%setup -q -T -b %{circt_source} -n circt-firtool-%{version}
%patch -P 0 -p1
%patch -P 2 -p1
%endif
# python
sed -i 's|message(FATAL_ERROR "CIRCT Python bindings|message(WARNING "CIRCT Python bindings|' CMakeLists.txt


%build
%global optflags $(echo "%{optflags} -fpermissive")
%global my_cmake_flags %{shrink:
	-D ENABLE_LINKER_BUILD_ID:BOOL=ON
	-D Python3_EXECUTABLE=%{__python3}
	-D CMAKE_SKIP_RPATH=ON
	-D BUILD_SHARED_LIBS=ON
	-D CMAKE_VERBOSE_MAKEFILE=OFF
	-D CMAKE_BUILD_TYPE=RelWithDebInfo
	-D LLVM_EXTERNAL_LIT=%{_bindir}/lit
	-D CIRCT_BUILD_TOOLS=ON
	-D CIRCT_INCLUDE_TESTS=OFF
}

%if %{with_ortool}
%define my_ortool_flags -D OR_TOOLS_DISABLE=OFF
%else
%define my_ortool_flags -D OR_TOOLS_DISABLE=ON
%endif

%if %{unified_build}
%cmake -S llvm/llvm -Wno-dev \
        %{my_cmake_flags} %{my_ortool_flags} \
       -D LLVM_ENABLE_PROJECTS=mlir \
       -D BUILD_SHARED_LIBS=OFF \
       -D LLVM_STATIC_LINK_CXX_STDLIB=ON \
       -D LLVM_ENABLE_ASSERTIONS=ON \
       -D LLVM_BUILD_EXAMPLES=OFF \
       -D LLVM_ENABLE_BINDINGS=OFF \
       -D LLVM_ENABLE_OCAMLDOC=OFF \
       -D LLVM_EXTERNAL_PROJECTS=circt \
       -D LLVM_EXTERNAL_CIRCT_SOURCE_DIR="${PWD}/.." \
%if %{with_python}
       -D CIRCT_BINDINGS_PYTHON_ENABLED=ON \
       -D CIRCT_ENABLE_FRONTENDS=PyCDE \
       -D MLIR_ENABLE_BINDINGS_PYTHON=ON
%else
       -D CIRCT_BINDINGS_PYTHON_ENABLED=OFF \
       -D MLIR_ENABLE_BINDINGS_PYTHON=OFF
%endif
%else
%cmake -Wno-dev -DMLIR_TABLEGEN_EXE=%{_bindir}/mlir-tblgen \
        %{my_cmake_flags} %{my_ortool_flags}
%endif
%cmake_build


%install
%cmake_install


%files
%license LICENSE
%doc README.md
%{_bindir}/*
%{_libdir}/lib*.so.*

%files devel
%{_includedir}/*
%{_libdir}/lib*.so
%{_libdir}/cmake/%{name}

%if %{with_python}
%files python3
%{python3_sitearch}/circt
%endif


%changelog
* Sun Jun 21 2026 Alex Fan <alex.fan.q@gmail.com>
- bump to tag firtool 1.126.0

* Tue Jan 06 2026 Alex Fan <alex.fan.q@gmail.com>
- bump to tag firtool 1.105.0

* Mon May 12 2025 Alex Fan <alex.fan.q@gmail.com>
- bump to tag firtool 1.81.0

* Tue Jul 30 2024 Alex Fan <alex.fan.q@gmail.com>
- bump to tag firtool 1.65.0
- migrate to unified build
- enable building python binding, still broken

* Wed Jul 12 2023 Balint Cristian <cristian.balint@gmail.com>
- github update releases

