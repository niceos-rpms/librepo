Name:           librepo
Version:        1.20.0
Release:        1%{?dist}
Summary:        Library for working with package repositories
Summary(ru):    Библиотека для работы с репозиториями пакетов

License:        LGPL-2.1-or-later
URL:            https://github.com/rpm-software-management/librepo
Source0:        https://github.com/rpm-software-management/librepo/archive/refs/tags/1.20.0.tar.gz#%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  attr-devel
BuildRequires:  check-devel
BuildRequires:  cmake
BuildRequires:  curl-devel
BuildRequires:  doxygen
BuildRequires:  gcc
BuildRequires:  glib-devel
BuildRequires:  gpgme-devel
BuildRequires:  libxml2-devel
BuildRequires:  openssl-devel
BuildRequires:  python3-devel
BuildRequires:  python3-sphinx
BuildRequires:  zchunk-devel

Requires:       curl-libs
Requires:       gpgme
Requires:       zchunk

%description
librepo provides a C API (libcurl-like) for downloading packages and rpm-md
repository metadata over multiple protocols such as HTTP, HTTPS, and FTP. It is
commonly used by package management tools to access and handle repository
content.

%description -l ru
librepo предоставляет C API (в стиле libcurl) для загрузки пакетов и метаданных
репозиториев rpm-md по различным протоколам, таким как HTTP, HTTPS и FTP. Обычно
используется инструментами управления пакетами для доступа к содержимому
репозиториев и работы с ним.

%package        devel
Summary:        Development files for librepo
Summary(ru):    Файлы разработки для librepo
Requires:       curl-devel
Requires:       glib-devel
Requires:       libxml2-devel
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains header files, pkg-config data and development symlinks
needed to build software against librepo.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, данные pkg-config и ссылки для разработки,
необходимые для сборки программ, использующих librepo.

%package        -n python3-librepo
Summary:        Python 3 bindings for the librepo library
Summary(ru):    Привязки Python 3 для библиотеки librepo
Requires:       %{name} = %{version}-%{release}
Requires:       python3-packaging
Requires:       python3-sphinx

%description -n python3-librepo
Python 3 bindings for librepo, allowing applications written in Python to use
librepo functionality to download and handle repository metadata.

%description -l ru -n python3-librepo
Привязки Python 3 для librepo, позволяющие приложениям на Python использовать
возможности librepo для загрузки и обработки метаданных репозиториев.

%prep
%autosetup -p1

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DENABLE_PYTHON=ON \
    -DENABLE_TESTS=ON
%cmake_build

%install
%cmake_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc README.md
%attr(0755,root,root) %{_libdir}/%{name}.so.*

%files devel
%{_includedir}/%{name}/
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%files -n python3-librepo
%{python3_sitearch}/%{name}/

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.20.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
