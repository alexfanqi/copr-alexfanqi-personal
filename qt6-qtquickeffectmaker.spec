%global qt_module qtquickeffectmaker

# COPR creates one source RPM for all selected chroots. Include each
# source so the binary build can select the matching private Qt API.
%global qt_leap 6.9.1
%global qt_f44 6.11.3
%global qt_current 6.12.1

Name:    qt6-%{qt_module}
Summary: Qt 6 Quick Effect Maker
# Leap 16's RPM macros can leave leap_version as a literal placeholder.
%if "%{?dist}" == ".suse.lp160" || "%{?leap_version}" == "160000"
Version: %{qt_leap}
%global qt_source 2
%elif 0%{?fedora} == 44
Version: %{qt_f44}
%global qt_source 1
%else
Version: %{qt_current}
%global qt_source 0
%endif
%if 0%{?suse_version}
Release: 1%{?dist}
%else
Release: %autorelease
%endif
License: GPL-3.0-only
URL:     https://www.qt.io/

Source0: https://download.qt.io/official_releases/qt/6.12/%{qt_current}/submodules/%{qt_module}-everywhere-src-%{qt_current}.tar.xz
Source1: https://download.qt.io/official_releases/qt/6.11/%{qt_f44}/submodules/%{qt_module}-everywhere-src-%{qt_f44}.tar.xz
Source2: https://download.qt.io/archive/qt/6.9/%{qt_leap}/submodules/%{qt_module}-everywhere-src-%{qt_leap}.tar.xz
Patch0:  https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/qt6-qtquickeffectmaker-qml-fix.patch

BuildRequires: cmake
BuildRequires: gcc-c++
%if 0%{?suse_version}
BuildRequires: ninja
BuildRequires: qt6-macros
BuildRequires: cmake(Qt6Core) >= %{version}
BuildRequires: qt6-quick-private-devel
BuildRequires: qt6-shadertools-private-devel
BuildRequires: qt6-quick3dglslparser-private-devel
Requires:      qt6-declarative-imports
%else
BuildRequires: ninja-build
BuildRequires: qt6-rpm-macros >= %{version}
BuildRequires: qt6-qtbase-static >= %{version}
BuildRequires: qt6-qtbase-private-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: qt6-qtdeclarative-static
BuildRequires: qt6-qtshadertools-devel
BuildRequires: qt6-qtquick3d-devel
%endif

%description
The Qt 6 Quick Effect Maker 

%if 0%{?examples}
%package examples
Summary: Programming examples for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description examples
%{summary}.
%endif

%prep
%setup -q -T -b %{qt_source} -n %{qt_module}-everywhere-src-%{version}
%patch -P 0 -p1

%build
%cmake_qt6 -DQT_BUILD_EXAMPLES=%{?examples:ON}%{!?examples:OFF} \
           -DQT_GENERATE_SBOM=OFF
%if 0%{?suse_version}
%{qt6_build}
%else
%cmake_build
%endif

%install
%if 0%{?suse_version}
%{qt6_install}
%else
%cmake_install
%endif
mkdir -p %{buildroot}%{_bindir}
ln %{buildroot}%{_qt6_bindir}/qqem %{buildroot}%{_bindir}/qqem-qt6

%files
%license LICENSES/*
%{_bindir}/qqem-qt6
%{_qt6_bindir}/qqem
%{_qt6_qmldir}/QtQuickEffectMaker/

%if 0%{?examples}
%files examples
%{_qt6_examplesdir}/
%endif


%changelog
* Sat Jun 20 2026 Alex Fan <alex.fan.q@gmail.com> - 6.10.3-1
- 6.10.3

* Tue Jan 06 2026 Alex Fan <alex.fan.q@gmail.com> - 6.9.3-1
- 6.9.3

* Thu Mar 06 2025 Alex Fan <alex.fan.q@gmail.com> - 6.8.2-1
- 6.8.2
- migrate to SPDX license

* Wed Jul 10 2024 Alex Fan <alex.fan.q@gmail.com> - 6.7.2-2
- bump to 6.7.2

* Mon Jun 17 2024 Alex Fan <alex.fan.q@gmail.com> - 6.7.1-2
- fix qml import

* Mon Jun 17 2024 Alex Fan <alex.fan.q@gmail.com> - 6.7.1-1
- 6.7.1
- import from copr loise/qt6-6.7.0

* Fri Apr 05 2024 Marie Loise Nolden <loise@kde.org> - 6.7.0-1
- 6.7.0

* Fri Dec 08 2023 Marie Loise Nolden <loise@kde.org> - 6.6.1-1
- 6.6.1

* Thu May 25 2023 Marie Loise Nolden <loise@kde.org> - 6.5.1-1
- 6.5.1

* Tue Apr 4 2023 Marie Loise Nolden <loise@kde.org> - 6.5.0-1
- 6.5.0

