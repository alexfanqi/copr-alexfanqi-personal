Name:           systemc
Version:        3.0.0
%if 0%{?suse_version}
Release:        1%{?dist}
%else
Release:        %autorelease
%endif
Summary:        SystemC is a set of C++ classes and macros which provide an event-driven simulation interface

License:        ASL 2.0 
URL:            https://www.accellera.org/downloads/standards/systemc
Source0:        https://github.com/accellera-official/systemc/archive/refs/tags/%{version}.tar.gz

Patch0: https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/systemc-CMakeLists-build-both-static-and-dynamic.patch
Patch1: https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/systemc-install-pkgconf.patch

BuildRequires:  cmake binutils gcc gcc-c++ make

%description
SystemC addresses the need for a system design and verification language that spans hardware 
and software. It is a language built in standard C++ by extending the language with a set of class libraries 
created for design and verification. Users worldwide are applying SystemC to system-level modeling, abstract 
analog/mixed-signal modeling, architectural exploration, performance modeling, software development, 
functional verification, and high-level synthesis.

%package devel
Summary:        systemc-devel contains SystemC headers and a statically linkable library.
Requires:       systemc = %{version}-%{release}

%description devel
SystemC addresses the need for a system design and verification language that spans hardware 
and software. It is a language built in standard C++ by extending the language with a set of class libraries 
created for design and verification. Users worldwide are applying SystemC to system-level modeling, abstract 
analog/mixed-signal modeling, architectural exploration, performance modeling, software development, 
functional verification, and high-level synthesis.

%prep
%autosetup -p1

%build
# SystemC applications supply sc_main when linking against the library.
%if 0%{?suse_version}
%global systemc_ldflags -DCMAKE_SHARED_LINKER_FLAGS="%{?build_ldflags} -Wl,--as-needed -Wl,-z,now"
%endif
%cmake -DCMAKE_INSTALL_INCLUDEDIR=include/systemc \
       %{?systemc_ldflags} \
       -DCMAKE_INSTALL_LIBDIR=%{_lib} \
       -DCMAKE_SKIP_INSTALL_RPATH=ON \
       -DBUILD_SHARED_LIBS=ON \
       -DCMAKE_CXX_STANDARD=17
%cmake_build

%install
%cmake_install

%files
%license %{_docdir}/systemc/LICENSE
%doc %{_docdir}/systemc
%{_libdir}/libsystemc.so*

%files devel
%{_libdir}/libsystemc.a
%{_libdir}/cmake/SystemCLanguage/
%{_libdir}/cmake/SystemCTLM/
%{_includedir}/systemc
%{_datadir}/pkgconfig/*.pc

%changelog
* Tue May 18 2021 Roy Spliet <nouveau@spliet.org>
- Rebase to SystemC 3.0

* Tue May 18 2021 Roy Spliet <nouveau@spliet.org>
- Update specfile to fix build for F33/F34

* Fri Jun  7 2019 Roy Spliet <nouveau@spliet.org>
- Initial release

