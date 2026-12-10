using System;
using System.Collections.Generic;
using System.Linq;

namespace grayzonewarfaremenu;

public static class BuildInfo
{
    public const string Version = "66sy-ad99c4";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// x2zv-608c
