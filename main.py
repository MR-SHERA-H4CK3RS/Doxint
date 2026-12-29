from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from core.config import load_settings
from core.reporter import save_report
from modules import gst, ifsc, pincode, upi, instagram, phone, email_domain

console = Console()


def banner():
    console.print(Panel.fit("[bold green]OPENTRACE OSINT[/bold green]\n[dim]Public-source & authorized intelligence toolkit[/dim]", border_style="green"))


def show_result(title, result):
    console.print(f"\n[bold cyan]{title}[/bold cyan]")
    console.print_json(data=result)
    path = save_report(title, result)
    console.print(f"[green]Report saved:[/green] {path}")


def main():
    settings = load_settings()
    banner()
    actions = {
        "1": ("GST business lookup", lambda: gst.lookup(Prompt.ask("GSTIN"), settings)),
        "2": ("IFSC branch lookup", lambda: ifsc.lookup(Prompt.ask("IFSC code"), settings)),
        "3": ("PIN code lookup", lambda: pincode.lookup(Prompt.ask("PIN code"), settings)),
        "4": ("UPI verification (own/authorized ID)", lambda: upi.lookup(Prompt.ask("UPI ID"), settings)),
        "5": ("Instagram public profile lookup", lambda: instagram.lookup(Prompt.ask("Public username"), settings)),
        "6": ("Phone number metadata", lambda: phone.lookup(Prompt.ask("Phone number with country code"))),
        "7": ("Email domain intelligence", lambda: email_domain.lookup(Prompt.ask("Email address"))),
        "0": ("Exit", None),
    }
    while True:
        table = Table(title="Main Menu", border_style="green")
        table.add_column("Option", style="bold green", width=8)
        table.add_column("Module")
        for key, (label, _) in actions.items():
            table.add_row(key, label)
        console.print(table)
        choice = Prompt.ask("Select module", choices=list(actions.keys()), default="0")
        if choice == "0":
            console.print("[green]Goodbye.[/green]")
            break
        label, callback = actions[choice]
        try:
            result = callback()
            show_result(label, result)
        except Exception as exc:
            console.print(f"[bold red]Error:[/bold red] {exc}")
        Prompt.ask("Press Enter to continue", default="")


if __name__ == "__main__":
    main()
