%{?!python3_pkgversion:%global python3_pkgversion 3}

%global srcname pyexcel-io

Name:           pyexcel-io
Version:        0.6.8
Release:        2%{?dist}
Summary:        A python library to read and write structured data in csv, zipped csvformat and to/from databases
License:        New BSD
URL:            https://github.com/pyexcel/pyexcel-io
Source0:        https://github.com/pyexcel/pyexcel-io/archive/refs/tags/v%{version}.tar.gz#/%{srcname}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  python%{python3_pkgversion}-lml
BuildRequires:  python%{python3_pkgversion}-chardet
BuildRequires:  python%{python3_pkgversion}-sqlalchemy
BuildRequires:  python%{python3_pkgversion}-pynose
BuildRequires:  python%{python3_pkgversion}-pytest

%{?python_enable_dependency_generator}
%generate_buildrequires

%define _description %{expand:
pyexcel-io provides one application programming interface(API) to read
and write the data in excel format, import the data into and export the data
from database. It provides support for csv(z) format, django database and
sqlalchemy supported databases.
}
%description
%_description


%package -n python%{python3_pkgversion}-%{srcname}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{srcname}}

%if %{undefined python_enable_dependency_generator} && %{undefined python_disable_dependency_generator}
# Put manual requires here:
Requires:       python%{python3_pkgversion}-foo
%endif

%description -n python%{python3_pkgversion}-%{srcname}
%_description


%prep
%autosetup -p1 -n %{srcname}-%{version}


%build
%pyproject_wheel


%install
rm -rf $RPM_BUILD_ROOT
%pyproject_install
%pyproject_save_files pyexcel_io


%check
# we don't use pyexcel
rm -f tests/test_pyexcel_integration.py
sed -i -e '/import pyexcel /d' tests/test_issues.py
sed -i -e '/get_io_type.*xls.*/,+1d' tests/test_io.py
%{__python3} -m nose \
  -e '.*test_issue_43' -e '.*test_write_xlsx_data'


%files -n  python%{python3_pkgversion}-%{srcname} -f %{pyproject_files}
%license LICENSE AGENT.md CHANGELOG.rst CONTRIBUTORS.rst
%doc README.rst 
# For noarch packages: sitelib
#{python3_sitelib}/%{srcname}/
#{python3_sitelib}/%{srcname}-%{version}-py%{python3_version}.egg-info/


%changelog
* Sun Dec  6 2026 Martin RS - 0.6.8
- Update
* Tue Mar 18 2025 Martin RS - 0.6.7.1
- Initial
