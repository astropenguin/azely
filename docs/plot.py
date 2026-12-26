# dependencies
import azely
import matplotlib.pyplot as plt
from matplotlib.dates import DateFormatter

# constants (locations)
ALMA_AOS = "ALMA AOS; -67d45m14.14476s; -23d01m23.03688s"
TOKYO = "Tokyo; 139d45m50.02092s; 35d40m36.69636s"

# constants (objects)
CEN_A = "Cen A; 201d21m54.2281566s; -43d01m08.8050291s"
M78 = "M78; 86d41m26.988s; 0d04m45.012s"
M87 = "M87; 187d42m21.3507621s; 12d23m28.0436859s"
M104 = "M104; 189d59m51.4778853s; -11d37m22.99618s"
SGR_A = "Sgr A*; 266d25m00.53985s; -29d00m28.1698992s"
SUN = "Sun"


def plot_one_liner() -> None:
    """Plot an example of one-liner."""
    fig, _ = plt.subplots(figsize=(12, 4))

    azely.calc(SUN, TOKYO, "2025-07-07", source=None).el.plot(
        ylabel="Elevation (deg)",
        ylim=(0, 90),
        grid=True,
    )

    fig.tight_layout()
    fig.savefig("docs/_static/one-liner.svg", metadata={"Date": None})


def plot_multiple_objects() -> None:
    """Plot an example of multiple objects."""
    fig, ax = plt.subplots(figsize=(12, 4))

    for obj in (SUN, SGR_A, M87, M104, CEN_A):
        df = azely.calc(obj, ALMA_AOS, "2017 April 11 UTC", source=None)
        df.el.plot(ax=ax, label=df.object.name)

    ax.set_title(f"Location: {df.location.name}")
    ax.set_ylabel("Elevation (deg)")
    ax.set_ylim(0, 90)
    ax.grid(which="both")
    ax.legend()

    fig.tight_layout()
    fig.savefig("docs/_static/multiple-objects.svg", metadata={"Date": None})


def plot_lst_axis() -> None:
    """Plot an example of lst axis."""
    fig, ax_jst = plt.subplots(figsize=(12, 4))
    ax_lst = ax_jst.twiny()

    for obj in (M78, M87):
        df = azely.calc(obj, TOKYO, "2025-07-07", source=None)
        df.el.plot(ax=ax_jst, label=df.object.name)

    ax_jst.set_title(f"Location: {df.location.name}")
    ax_jst.set_ylabel("Elevation (deg)")
    ax_jst.set_ylim(0, 90)
    ax_jst.grid(which="both")
    ax_jst.legend()
    ax_jst.margins(0)

    # plot invisible elevation for the LST axis
    df.in_lst().el.plot(ax=ax_lst, alpha=0)
    ax_lst.xaxis.set_major_formatter(DateFormatter("%H:%M"))
    ax_lst.margins(0)

    fig.tight_layout()
    fig.autofmt_xdate(rotation=0)
    fig.savefig("docs/_static/lst-axis.svg", metadata={"Date": None})


if __name__ == "__main__":
    # make SVG files reproducible
    plt.rcParams["svg.hashsalt"] = "azely"

    plot_one_liner()
    plot_multiple_objects()
    plot_lst_axis()
