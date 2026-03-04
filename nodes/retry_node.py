async def retry_node(context):
    if context.get("issues"):
        print(f"RetryNode: wystąpiły problemy z {context['issues']}, ponawiam propozycję tylko dla tych agentów")
        # reset status dla problematycznego agenta
        for issue in context["issues"]:
            context[issue]["status"] = "pending"
        # usuń issues po ponownym uruchomieniu
        context["issues"] = []
    return context
