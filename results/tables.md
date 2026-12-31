Cells are mean ± standard deviation over seeds. Built by `scripts/report.py`.

## ROC-AUC by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.446 ± 0.018 | 0.592 ± 0.028  | 0.709 ± 0.036 |
| isot              | DistilBERT    | full     | 0.987 ± 0.003 | 0.684 ± 0.021 | 0.676 ± 0.034  | 0.685 ± 0.027 |
| isot              | length        | raw      | 0.670 ± 0.001 | 0.528 ± 0.015 | 0.481 ± 0.016  | 0.572 ± 0.007 |
| isot              | length        | full     | 0.673 ± 0.002 | 0.536 ± 0.014 | 0.486 ± 0.017  | 0.568 ± 0.002 |
| isot              | length        | dateline | 0.670 ± 0.001 | 0.524 ± 0.014 | 0.475 ± 0.017  | 0.567 ± 0.007 |
| isot              | style         | raw      | 0.981 ± 0.001 | 0.396 ± 0.011 | 0.716 ± 0.016  | 0.343 ± 0.008 |
| isot              | style         | full     | 0.853 ± 0.003 | 0.555 ± 0.013 | 0.515 ± 0.018  | 0.621 ± 0.005 |
| isot              | style         | dateline | 0.981 ± 0.001 | 0.403 ± 0.011 | 0.729 ± 0.019  | 0.350 ± 0.013 |
| isot              | words         | raw      | 1.000 ± 0.000 | 0.690 ± 0.009 | 0.788 ± 0.012  | 0.780 ± 0.002 |
| isot              | words         | full     | 0.998 ± 0.000 | 0.681 ± 0.014 | 0.741 ± 0.015  | 0.805 ± 0.009 |
| isot              | words         | dateline | 1.000 ± 0.000 | 0.665 ± 0.005 | 0.774 ± 0.012  | 0.773 ± 0.002 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.442 ± 0.028 | 0.554 ± 0.029  | 0.354 ± 0.026 |
| isot              | words + style | full     | 0.997 ± 0.000 | 0.647 ± 0.011 | 0.742 ± 0.011  | 0.801 ± 0.010 |
| isot              | words + style | dateline | 1.000 ± 0.000 | 0.519 ± 0.011 | 0.774 ± 0.013  | 0.501 ± 0.015 |
| isot+welfake_rest | DistilBERT    | raw      | 1.000 ± 0.000 | 0.876 ± 0.035 | 0.970 ± 0.002  | 0.551 ± 0.020 |
| isot+welfake_rest | DistilBERT    | full     | 0.978 ± 0.003 | 0.751 ± 0.053 | 0.874 ± 0.018  | 0.711 ± 0.040 |
| isot+welfake_rest | length        | raw      | 0.659 ± 0.001 | 0.619 ± 0.011 | 0.575 ± 0.009  | 0.594 ± 0.015 |
| isot+welfake_rest | length        | full     | 0.663 ± 0.003 | 0.626 ± 0.010 | 0.578 ± 0.008  | 0.592 ± 0.008 |
| isot+welfake_rest | length        | dateline | 0.657 ± 0.001 | 0.619 ± 0.011 | 0.576 ± 0.010  | 0.589 ± 0.017 |
| isot+welfake_rest | style         | raw      | 0.974 ± 0.001 | 0.469 ± 0.023 | 0.993 ± 0.001  | 0.443 ± 0.018 |
| isot+welfake_rest | style         | full     | 0.843 ± 0.004 | 0.640 ± 0.019 | 0.622 ± 0.015  | 0.642 ± 0.007 |
| isot+welfake_rest | style         | dateline | 0.974 ± 0.001 | 0.474 ± 0.035 | 0.993 ± 0.001  | 0.433 ± 0.030 |
| isot+welfake_rest | words         | raw      | 1.000 ± 0.000 | 0.893 ± 0.006 | 0.996 ± 0.001  | 0.760 ± 0.009 |
| isot+welfake_rest | words         | full     | 0.995 ± 0.000 | 0.836 ± 0.007 | 0.968 ± 0.003  | 0.820 ± 0.007 |
| isot+welfake_rest | words         | dateline | 1.000 ± 0.000 | 0.889 ± 0.003 | 0.994 ± 0.001  | 0.782 ± 0.007 |
| isot+welfake_rest | words + style | raw      | 1.000 ± 0.000 | 0.827 ± 0.026 | 0.999 ± 0.000  | 0.585 ± 0.021 |
| isot+welfake_rest | words + style | full     | 0.994 ± 0.000 | 0.811 ± 0.006 | 0.953 ± 0.003  | 0.802 ± 0.014 |
| isot+welfake_rest | words + style | dateline | 1.000 ± 0.000 | 0.807 ± 0.019 | 0.998 ± 0.001  | 0.659 ± 0.019 |
| mcintire          | length        | raw      | 0.462 ± 0.014 | 0.701 ± 0.016 | 0.657 ± 0.010  | 0.455 ± 0.006 |
| mcintire          | length        | full     | 0.478 ± 0.011 | 0.704 ± 0.017 | 0.651 ± 0.010  | 0.445 ± 0.012 |
| mcintire          | length        | dateline | 0.461 ± 0.014 | 0.701 ± 0.016 | 0.657 ± 0.010  | 0.454 ± 0.006 |
| mcintire          | style         | raw      | 0.736 ± 0.025 | 0.923 ± 0.006 | 0.263 ± 0.020  | 0.796 ± 0.013 |
| mcintire          | style         | full     | 0.534 ± 0.019 | 0.723 ± 0.016 | 0.662 ± 0.010  | 0.506 ± 0.006 |
| mcintire          | style         | dateline | 0.773 ± 0.015 | 0.924 ± 0.005 | 0.261 ± 0.013  | 0.800 ± 0.012 |
| mcintire          | words         | raw      | 0.737 ± 0.015 | 0.992 ± 0.002 | 0.938 ± 0.003  | 0.839 ± 0.005 |
| mcintire          | words         | full     | 0.722 ± 0.010 | 0.983 ± 0.003 | 0.918 ± 0.003  | 0.772 ± 0.011 |
| mcintire          | words         | dateline | 0.782 ± 0.006 | 0.992 ± 0.002 | 0.938 ± 0.003  | 0.839 ± 0.007 |
| mcintire          | words + style | raw      | 0.679 ± 0.018 | 0.991 ± 0.002 | 0.813 ± 0.023  | 0.813 ± 0.018 |
| mcintire          | words + style | full     | 0.770 ± 0.013 | 0.974 ± 0.005 | 0.914 ± 0.002  | 0.742 ± 0.008 |
| mcintire          | words + style | dateline | 0.761 ± 0.013 | 0.991 ± 0.002 | 0.822 ± 0.017  | 0.816 ± 0.016 |
| welfake_rest      | length        | raw      | 0.429 ± 0.006 | 0.695 ± 0.013 | 0.671 ± 0.007  | 0.415 ± 0.023 |
| welfake_rest      | length        | full     | 0.435 ± 0.008 | 0.696 ± 0.011 | 0.669 ± 0.008  | 0.410 ± 0.028 |
| welfake_rest      | length        | dateline | 0.427 ± 0.006 | 0.695 ± 0.013 | 0.671 ± 0.007  | 0.415 ± 0.023 |
| welfake_rest      | style         | raw      | 0.522 ± 0.010 | 0.558 ± 0.031 | 0.998 ± 0.000  | 0.423 ± 0.033 |
| welfake_rest      | style         | full     | 0.477 ± 0.015 | 0.694 ± 0.017 | 0.704 ± 0.010  | 0.530 ± 0.023 |
| welfake_rest      | style         | dateline | 0.534 ± 0.008 | 0.558 ± 0.031 | 0.998 ± 0.000  | 0.423 ± 0.033 |
| welfake_rest      | words         | raw      | 0.722 ± 0.012 | 0.927 ± 0.003 | 0.999 ± 0.000  | 0.694 ± 0.010 |
| welfake_rest      | words         | full     | 0.793 ± 0.009 | 0.937 ± 0.001 | 0.990 ± 0.001  | 0.721 ± 0.007 |
| welfake_rest      | words         | dateline | 0.788 ± 0.009 | 0.927 ± 0.003 | 0.999 ± 0.000  | 0.694 ± 0.010 |
| welfake_rest      | words + style | raw      | 0.363 ± 0.066 | 0.821 ± 0.029 | 0.999 ± 0.000  | 0.560 ± 0.034 |
| welfake_rest      | words + style | full     | 0.727 ± 0.012 | 0.872 ± 0.010 | 0.984 ± 0.001  | 0.677 ± 0.010 |
| welfake_rest      | words + style | dateline | 0.489 ± 0.036 | 0.821 ± 0.029 | 0.999 ± 0.000  | 0.560 ± 0.034 |

## Balanced accuracy by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.525 ± 0.004 | 0.518 ± 0.013  | 0.515 ± 0.004 |
| isot              | DistilBERT    | full     | 0.943 ± 0.012 | 0.616 ± 0.027 | 0.608 ± 0.022  | 0.562 ± 0.033 |
| isot              | length        | raw      | 0.613 ± 0.002 | 0.505 ± 0.010 | 0.472 ± 0.012  | 0.592 ± 0.014 |
| isot              | length        | full     | 0.612 ± 0.003 | 0.517 ± 0.019 | 0.487 ± 0.022  | 0.583 ± 0.012 |
| isot              | length        | dateline | 0.612 ± 0.002 | 0.502 ± 0.007 | 0.468 ± 0.016  | 0.582 ± 0.017 |
| isot              | style         | raw      | 0.925 ± 0.002 | 0.374 ± 0.005 | 0.574 ± 0.006  | 0.357 ± 0.014 |
| isot              | style         | full     | 0.772 ± 0.003 | 0.542 ± 0.014 | 0.515 ± 0.020  | 0.579 ± 0.009 |
| isot              | style         | dateline | 0.925 ± 0.002 | 0.375 ± 0.007 | 0.572 ± 0.006  | 0.340 ± 0.017 |
| isot              | words         | raw      | 0.997 ± 0.000 | 0.625 ± 0.005 | 0.713 ± 0.010  | 0.625 ± 0.005 |
| isot              | words         | full     | 0.981 ± 0.002 | 0.574 ± 0.014 | 0.615 ± 0.009  | 0.559 ± 0.004 |
| isot              | words         | dateline | 0.994 ± 0.001 | 0.620 ± 0.011 | 0.706 ± 0.007  | 0.645 ± 0.010 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.474 ± 0.061 | 0.514 ± 0.049  | 0.470 ± 0.104 |
| isot              | words + style | full     | 0.977 ± 0.002 | 0.557 ± 0.012 | 0.617 ± 0.008  | 0.553 ± 0.004 |
| isot              | words + style | dateline | 0.994 ± 0.001 | 0.456 ± 0.010 | 0.589 ± 0.009  | 0.449 ± 0.017 |
| isot+welfake_rest | DistilBERT    | raw      | 0.993 ± 0.004 | 0.763 ± 0.034 | 0.915 ± 0.013  | 0.521 ± 0.031 |
| isot+welfake_rest | DistilBERT    | full     | 0.913 ± 0.011 | 0.677 ± 0.032 | 0.780 ± 0.043  | 0.592 ± 0.004 |
| isot+welfake_rest | length        | raw      | 0.601 ± 0.002 | 0.541 ± 0.011 | 0.520 ± 0.006  | 0.595 ± 0.011 |
| isot+welfake_rest | length        | full     | 0.602 ± 0.002 | 0.546 ± 0.008 | 0.524 ± 0.005  | 0.600 ± 0.014 |
| isot+welfake_rest | length        | dateline | 0.601 ± 0.003 | 0.543 ± 0.008 | 0.522 ± 0.005  | 0.590 ± 0.015 |
| isot+welfake_rest | style         | raw      | 0.915 ± 0.002 | 0.458 ± 0.007 | 0.931 ± 0.005  | 0.483 ± 0.003 |
| isot+welfake_rest | style         | full     | 0.759 ± 0.003 | 0.606 ± 0.019 | 0.596 ± 0.014  | 0.614 ± 0.008 |
| isot+welfake_rest | style         | dateline | 0.915 ± 0.003 | 0.463 ± 0.007 | 0.935 ± 0.005  | 0.472 ± 0.005 |
| isot+welfake_rest | words         | raw      | 0.997 ± 0.000 | 0.689 ± 0.009 | 0.970 ± 0.002  | 0.589 ± 0.008 |
| isot+welfake_rest | words         | full     | 0.959 ± 0.002 | 0.708 ± 0.008 | 0.904 ± 0.005  | 0.620 ± 0.018 |
| isot+welfake_rest | words         | dateline | 0.992 ± 0.001 | 0.724 ± 0.008 | 0.963 ± 0.002  | 0.620 ± 0.011 |
| isot+welfake_rest | words + style | raw      | 0.999 ± 0.000 | 0.501 ± 0.001 | 0.992 ± 0.000  | 0.500 ± 0.000 |
| isot+welfake_rest | words + style | full     | 0.954 ± 0.002 | 0.694 ± 0.007 | 0.875 ± 0.005  | 0.614 ± 0.023 |
| isot+welfake_rest | words + style | dateline | 0.993 ± 0.001 | 0.554 ± 0.008 | 0.983 ± 0.002  | 0.514 ± 0.005 |
| mcintire          | length        | raw      | 0.506 ± 0.007 | 0.654 ± 0.014 | 0.615 ± 0.007  | 0.493 ± 0.016 |
| mcintire          | length        | full     | 0.515 ± 0.006 | 0.654 ± 0.020 | 0.614 ± 0.008  | 0.499 ± 0.010 |
| mcintire          | length        | dateline | 0.505 ± 0.006 | 0.654 ± 0.015 | 0.616 ± 0.008  | 0.493 ± 0.015 |
| mcintire          | style         | raw      | 0.506 ± 0.001 | 0.844 ± 0.004 | 0.422 ± 0.006  | 0.713 ± 0.013 |
| mcintire          | style         | full     | 0.518 ± 0.008 | 0.670 ± 0.010 | 0.614 ± 0.008  | 0.529 ± 0.013 |
| mcintire          | style         | dateline | 0.512 ± 0.001 | 0.846 ± 0.002 | 0.424 ± 0.005  | 0.714 ± 0.009 |
| mcintire          | words         | raw      | 0.665 ± 0.011 | 0.953 ± 0.005 | 0.773 ± 0.008  | 0.771 ± 0.008 |
| mcintire          | words         | full     | 0.656 ± 0.009 | 0.933 ± 0.008 | 0.770 ± 0.004  | 0.730 ± 0.011 |
| mcintire          | words         | dateline | 0.699 ± 0.003 | 0.954 ± 0.005 | 0.775 ± 0.008  | 0.775 ± 0.009 |
| mcintire          | words + style | raw      | 0.567 ± 0.008 | 0.955 ± 0.006 | 0.636 ± 0.024  | 0.746 ± 0.026 |
| mcintire          | words + style | full     | 0.706 ± 0.009 | 0.912 ± 0.011 | 0.798 ± 0.004  | 0.701 ± 0.014 |
| mcintire          | words + style | dateline | 0.619 ± 0.015 | 0.956 ± 0.008 | 0.646 ± 0.019  | 0.751 ± 0.022 |
| welfake_rest      | length        | raw      | 0.414 ± 0.004 | 0.595 ± 0.011 | 0.597 ± 0.004  | 0.432 ± 0.011 |
| welfake_rest      | length        | full     | 0.418 ± 0.003 | 0.596 ± 0.006 | 0.596 ± 0.008  | 0.423 ± 0.008 |
| welfake_rest      | length        | dateline | 0.412 ± 0.004 | 0.595 ± 0.011 | 0.597 ± 0.004  | 0.432 ± 0.011 |
| welfake_rest      | style         | raw      | 0.461 ± 0.015 | 0.492 ± 0.002 | 0.983 ± 0.002  | 0.500 ± 0.000 |
| welfake_rest      | style         | full     | 0.470 ± 0.014 | 0.610 ± 0.017 | 0.622 ± 0.010  | 0.513 ± 0.014 |
| welfake_rest      | style         | dateline | 0.466 ± 0.016 | 0.492 ± 0.002 | 0.983 ± 0.002  | 0.500 ± 0.000 |
| welfake_rest      | words         | raw      | 0.626 ± 0.007 | 0.718 ± 0.008 | 0.985 ± 0.002  | 0.566 ± 0.011 |
| welfake_rest      | words         | full     | 0.702 ± 0.008 | 0.845 ± 0.008 | 0.947 ± 0.004  | 0.648 ± 0.018 |
| welfake_rest      | words         | dateline | 0.679 ± 0.006 | 0.718 ± 0.008 | 0.985 ± 0.002  | 0.566 ± 0.011 |
| welfake_rest      | words + style | raw      | 0.409 ± 0.038 | 0.499 ± 0.002 | 0.993 ± 0.001  | 0.500 ± 0.000 |
| welfake_rest      | words + style | full     | 0.656 ± 0.007 | 0.770 ± 0.015 | 0.934 ± 0.002  | 0.607 ± 0.032 |
| welfake_rest      | words + style | dateline | 0.455 ± 0.032 | 0.499 ± 0.002 | 0.993 ± 0.001  | 0.500 ± 0.000 |

## Accuracy by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.525 ± 0.004 | 0.518 ± 0.013  | 0.515 ± 0.004 |
| isot              | DistilBERT    | full     | 0.943 ± 0.012 | 0.616 ± 0.027 | 0.608 ± 0.022  | 0.563 ± 0.033 |
| isot              | length        | raw      | 0.620 ± 0.003 | 0.504 ± 0.010 | 0.494 ± 0.015  | 0.592 ± 0.014 |
| isot              | length        | full     | 0.619 ± 0.003 | 0.517 ± 0.019 | 0.508 ± 0.026  | 0.582 ± 0.012 |
| isot              | length        | dateline | 0.620 ± 0.002 | 0.502 ± 0.007 | 0.491 ± 0.018  | 0.581 ± 0.017 |
| isot              | style         | raw      | 0.927 ± 0.002 | 0.374 ± 0.004 | 0.663 ± 0.005  | 0.367 ± 0.015 |
| isot              | style         | full     | 0.780 ± 0.003 | 0.542 ± 0.014 | 0.510 ± 0.022  | 0.576 ± 0.009 |
| isot              | style         | dateline | 0.926 ± 0.002 | 0.375 ± 0.007 | 0.661 ± 0.005  | 0.350 ± 0.018 |
| isot              | words         | raw      | 0.997 ± 0.000 | 0.625 ± 0.005 | 0.690 ± 0.010  | 0.615 ± 0.005 |
| isot              | words         | full     | 0.982 ± 0.002 | 0.575 ± 0.014 | 0.550 ± 0.010  | 0.545 ± 0.004 |
| isot              | words         | dateline | 0.994 ± 0.001 | 0.620 ± 0.011 | 0.704 ± 0.007  | 0.636 ± 0.010 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.474 ± 0.062 | 0.480 ± 0.085  | 0.462 ± 0.098 |
| isot              | words + style | full     | 0.978 ± 0.002 | 0.558 ± 0.012 | 0.553 ± 0.010  | 0.539 ± 0.004 |
| isot              | words + style | dateline | 0.995 ± 0.001 | 0.455 ± 0.010 | 0.674 ± 0.006  | 0.456 ± 0.017 |
| isot+welfake_rest | DistilBERT    | raw      | 0.993 ± 0.004 | 0.763 ± 0.034 | 0.915 ± 0.013  | 0.521 ± 0.031 |
| isot+welfake_rest | DistilBERT    | full     | 0.913 ± 0.011 | 0.677 ± 0.032 | 0.780 ± 0.043  | 0.592 ± 0.004 |
| isot+welfake_rest | length        | raw      | 0.614 ± 0.002 | 0.540 ± 0.011 | 0.574 ± 0.005  | 0.598 ± 0.011 |
| isot+welfake_rest | length        | full     | 0.615 ± 0.002 | 0.545 ± 0.008 | 0.578 ± 0.004  | 0.602 ± 0.014 |
| isot+welfake_rest | length        | dateline | 0.614 ± 0.004 | 0.542 ± 0.008 | 0.575 ± 0.004  | 0.592 ± 0.015 |
| isot+welfake_rest | style         | raw      | 0.915 ± 0.002 | 0.459 ± 0.007 | 0.943 ± 0.004  | 0.470 ± 0.003 |
| isot+welfake_rest | style         | full     | 0.770 ± 0.003 | 0.605 ± 0.020 | 0.629 ± 0.015  | 0.613 ± 0.008 |
| isot+welfake_rest | style         | dateline | 0.915 ± 0.003 | 0.464 ± 0.007 | 0.947 ± 0.004  | 0.459 ± 0.005 |
| isot+welfake_rest | words         | raw      | 0.997 ± 0.000 | 0.690 ± 0.009 | 0.972 ± 0.002  | 0.577 ± 0.008 |
| isot+welfake_rest | words         | full     | 0.963 ± 0.002 | 0.709 ± 0.008 | 0.898 ± 0.005  | 0.608 ± 0.018 |
| isot+welfake_rest | words         | dateline | 0.992 ± 0.000 | 0.725 ± 0.008 | 0.967 ± 0.002  | 0.610 ± 0.011 |
| isot+welfake_rest | words + style | raw      | 0.999 ± 0.000 | 0.503 ± 0.001 | 0.991 ± 0.001  | 0.485 ± 0.000 |
| isot+welfake_rest | words + style | full     | 0.957 ± 0.002 | 0.695 ± 0.007 | 0.866 ± 0.005  | 0.604 ± 0.024 |
| isot+welfake_rest | words + style | dateline | 0.993 ± 0.001 | 0.556 ± 0.008 | 0.984 ± 0.002  | 0.499 ± 0.005 |
| mcintire          | length        | raw      | 0.478 ± 0.006 | 0.654 ± 0.014 | 0.617 ± 0.008  | 0.487 ± 0.016 |
| mcintire          | length        | full     | 0.486 ± 0.004 | 0.654 ± 0.020 | 0.615 ± 0.007  | 0.493 ± 0.009 |
| mcintire          | length        | dateline | 0.478 ± 0.006 | 0.653 ± 0.015 | 0.617 ± 0.009  | 0.487 ± 0.015 |
| mcintire          | style         | raw      | 0.451 ± 0.001 | 0.844 ± 0.004 | 0.332 ± 0.005  | 0.708 ± 0.013 |
| mcintire          | style         | full     | 0.491 ± 0.008 | 0.670 ± 0.010 | 0.611 ± 0.008  | 0.522 ± 0.012 |
| mcintire          | style         | dateline | 0.459 ± 0.001 | 0.846 ± 0.002 | 0.333 ± 0.004  | 0.709 ± 0.010 |
| mcintire          | words         | raw      | 0.651 ± 0.012 | 0.953 ± 0.005 | 0.732 ± 0.010  | 0.768 ± 0.008 |
| mcintire          | words         | full     | 0.655 ± 0.010 | 0.933 ± 0.008 | 0.732 ± 0.006  | 0.727 ± 0.011 |
| mcintire          | words         | dateline | 0.690 ± 0.004 | 0.954 ± 0.005 | 0.734 ± 0.010  | 0.772 ± 0.009 |
| mcintire          | words + style | raw      | 0.526 ± 0.009 | 0.955 ± 0.006 | 0.567 ± 0.028  | 0.745 ± 0.026 |
| mcintire          | words + style | full     | 0.714 ± 0.011 | 0.912 ± 0.011 | 0.769 ± 0.004  | 0.697 ± 0.014 |
| mcintire          | words + style | dateline | 0.583 ± 0.017 | 0.956 ± 0.008 | 0.579 ± 0.022  | 0.750 ± 0.022 |
| welfake_rest      | length        | raw      | 0.441 ± 0.003 | 0.594 ± 0.011 | 0.657 ± 0.005  | 0.441 ± 0.012 |
| welfake_rest      | length        | full     | 0.444 ± 0.002 | 0.595 ± 0.006 | 0.656 ± 0.007  | 0.432 ± 0.008 |
| welfake_rest      | length        | dateline | 0.439 ± 0.003 | 0.594 ± 0.011 | 0.657 ± 0.005  | 0.441 ± 0.012 |
| welfake_rest      | style         | raw      | 0.485 ± 0.014 | 0.493 ± 0.002 | 0.984 ± 0.002  | 0.485 ± 0.000 |
| welfake_rest      | style         | full     | 0.495 ± 0.013 | 0.609 ± 0.017 | 0.680 ± 0.009  | 0.521 ± 0.013 |
| welfake_rest      | style         | dateline | 0.491 ± 0.014 | 0.493 ± 0.002 | 0.984 ± 0.002  | 0.485 ± 0.000 |
| welfake_rest      | words         | raw      | 0.596 ± 0.007 | 0.719 ± 0.008 | 0.986 ± 0.002  | 0.555 ± 0.011 |
| welfake_rest      | words         | full     | 0.720 ± 0.008 | 0.845 ± 0.008 | 0.952 ± 0.003  | 0.644 ± 0.018 |
| welfake_rest      | words         | dateline | 0.655 ± 0.006 | 0.719 ± 0.008 | 0.986 ± 0.002  | 0.555 ± 0.011 |
| welfake_rest      | words + style | raw      | 0.422 ± 0.038 | 0.501 ± 0.002 | 0.993 ± 0.001  | 0.485 ± 0.000 |
| welfake_rest      | words + style | full     | 0.670 ± 0.008 | 0.771 ± 0.015 | 0.938 ± 0.002  | 0.604 ± 0.032 |
| welfake_rest      | words + style | dateline | 0.473 ± 0.032 | 0.501 ± 0.002 | 0.993 ± 0.001  | 0.485 ± 0.000 |

## ISOT fake articles caught, plain and dressed as Reuters reports

| train             | model         | level    | fake_caught   | dateline_only_fake_caught   | punctuation_only_fake_caught   | disguised_fake_caught   |
|:------------------|:--------------|:---------|:--------------|:----------------------------|:-------------------------------|:------------------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.000 ± 0.000               | 1.000 ± 0.000                  | 0.000 ± 0.000           |
| isot              | DistilBERT    | full     | 0.923 ± 0.033 | 0.923 ± 0.033               | 0.923 ± 0.033                  | 0.923 ± 0.033           |
| isot              | length        | raw      | 0.550 ± 0.016 | 0.550 ± 0.013               | 0.550 ± 0.016                  | 0.550 ± 0.013           |
| isot              | length        | full     | 0.555 ± 0.025 | 0.555 ± 0.025               | 0.555 ± 0.025                  | 0.555 ± 0.025           |
| isot              | length        | dateline | 0.545 ± 0.009 | 0.545 ± 0.009               | 0.545 ± 0.009                  | 0.545 ± 0.009           |
| isot              | style         | raw      | 0.908 ± 0.003 | 0.898 ± 0.004               | 0.041 ± 0.005                  | 0.038 ± 0.004           |
| isot              | style         | full     | 0.697 ± 0.008 | 0.697 ± 0.008               | 0.697 ± 0.008                  | 0.697 ± 0.008           |
| isot              | style         | dateline | 0.910 ± 0.003 | 0.910 ± 0.003               | 0.040 ± 0.005                  | 0.040 ± 0.005           |
| isot              | words         | raw      | 0.995 ± 0.001 | 0.962 ± 0.004               | 0.983 ± 0.002                  | 0.902 ± 0.008           |
| isot              | words         | full     | 0.974 ± 0.003 | 0.974 ± 0.003               | 0.974 ± 0.003                  | 0.974 ± 0.003           |
| isot              | words         | dateline | 0.990 ± 0.001 | 0.990 ± 0.001               | 0.964 ± 0.003                  | 0.964 ± 0.003           |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.000 ± 0.000               | 0.927 ± 0.093                  | 0.000 ± 0.000           |
| isot              | words + style | full     | 0.970 ± 0.004 | 0.970 ± 0.004               | 0.970 ± 0.004                  | 0.970 ± 0.004           |
| isot              | words + style | dateline | 0.993 ± 0.001 | 0.993 ± 0.001               | 0.599 ± 0.051                  | 0.599 ± 0.051           |
| isot+welfake_rest | DistilBERT    | raw      | 0.987 ± 0.008 | 0.000 ± 0.000               | 0.885 ± 0.046                  | 0.000 ± 0.000           |
| isot+welfake_rest | DistilBERT    | full     | 0.880 ± 0.030 | 0.880 ± 0.030               | 0.880 ± 0.030                  | 0.880 ± 0.030           |
| isot+welfake_rest | length        | raw      | 0.480 ± 0.019 | 0.481 ± 0.020               | 0.480 ± 0.019                  | 0.481 ± 0.020           |
| isot+welfake_rest | length        | full     | 0.480 ± 0.026 | 0.480 ± 0.026               | 0.480 ± 0.026                  | 0.480 ± 0.026           |
| isot+welfake_rest | length        | dateline | 0.488 ± 0.020 | 0.488 ± 0.020               | 0.488 ± 0.020                  | 0.488 ± 0.020           |
| isot+welfake_rest | style         | raw      | 0.909 ± 0.003 | 0.898 ± 0.003               | 0.187 ± 0.022                  | 0.175 ± 0.021           |
| isot+welfake_rest | style         | full     | 0.660 ± 0.005 | 0.660 ± 0.005               | 0.660 ± 0.005                  | 0.660 ± 0.005           |
| isot+welfake_rest | style         | dateline | 0.913 ± 0.004 | 0.913 ± 0.004               | 0.175 ± 0.024                  | 0.175 ± 0.024           |
| isot+welfake_rest | words         | raw      | 0.996 ± 0.001 | 0.935 ± 0.004               | 0.983 ± 0.001                  | 0.856 ± 0.008           |
| isot+welfake_rest | words         | full     | 0.929 ± 0.004 | 0.929 ± 0.004               | 0.929 ± 0.004                  | 0.929 ± 0.004           |
| isot+welfake_rest | words         | dateline | 0.989 ± 0.002 | 0.989 ± 0.002               | 0.968 ± 0.002                  | 0.968 ± 0.002           |
| isot+welfake_rest | words + style | raw      | 1.000 ± 0.000 | 0.001 ± 0.001               | 0.747 ± 0.056                  | 0.000 ± 0.000           |
| isot+welfake_rest | words + style | full     | 0.920 ± 0.006 | 0.920 ± 0.006               | 0.920 ± 0.006                  | 0.920 ± 0.006           |
| isot+welfake_rest | words + style | dateline | 0.990 ± 0.001 | 0.990 ± 0.001               | 0.887 ± 0.011                  | 0.887 ± 0.011           |

## ISOT, random split against training on the past: ROC-AUC

| train   | model         | level    | time          | random        |
|:--------|:--------------|:---------|:--------------|:--------------|
| isot    | length        | raw      | 0.645 ± 0.001 | 0.670 ± 0.001 |
| isot    | length        | dateline | 0.645 ± 0.001 | 0.670 ± 0.001 |
| isot    | length        | full     | 0.648 ± 0.001 | 0.673 ± 0.002 |
| isot    | style         | raw      | 0.865 ± 0.041 | 0.981 ± 0.001 |
| isot    | style         | dateline | 0.868 ± 0.037 | 0.981 ± 0.001 |
| isot    | style         | full     | 0.816 ± 0.001 | 0.853 ± 0.003 |
| isot    | words         | raw      | 0.998 ± 0.000 | 1.000 ± 0.000 |
| isot    | words         | dateline | 0.992 ± 0.000 | 1.000 ± 0.000 |
| isot    | words         | full     | 0.994 ± 0.000 | 0.998 ± 0.000 |
| isot    | words + style | raw      | 1.000 ± 0.000 | 1.000 ± 0.000 |
| isot    | words + style | dateline | 0.758 ± 0.124 | 1.000 ± 0.000 |
| isot    | words + style | full     | 0.989 ± 0.001 | 0.997 ± 0.000 |

## ISOT, random split against training on the past: Balanced accuracy

| train   | model         | level    | time          | random        |
|:--------|:--------------|:---------|:--------------|:--------------|
| isot    | length        | raw      | 0.605 ± 0.002 | 0.613 ± 0.002 |
| isot    | length        | dateline | 0.605 ± 0.001 | 0.612 ± 0.002 |
| isot    | length        | full     | 0.606 ± 0.001 | 0.612 ± 0.003 |
| isot    | style         | raw      | 0.593 ± 0.005 | 0.925 ± 0.002 |
| isot    | style         | dateline | 0.595 ± 0.009 | 0.925 ± 0.002 |
| isot    | style         | full     | 0.723 ± 0.001 | 0.772 ± 0.003 |
| isot    | words         | raw      | 0.898 ± 0.000 | 0.997 ± 0.000 |
| isot    | words         | dateline | 0.824 ± 0.000 | 0.994 ± 0.001 |
| isot    | words         | full     | 0.961 ± 0.000 | 0.981 ± 0.002 |
| isot    | words + style | raw      | 0.964 ± 0.024 | 1.000 ± 0.000 |
| isot    | words + style | dateline | 0.596 ± 0.007 | 0.994 ± 0.001 |
| isot    | words + style | full     | 0.939 ± 0.002 | 0.977 ± 0.002 |

## Change of the ROC-AUC from raw text to full cleaning, 95% bootstrap intervals over articles

| train             | model         | test              | before               | after                | change [95% interval]   |
|:------------------|:--------------|:------------------|:---------------------|:---------------------|:------------------------|
| mcintire          | words         | ISOT              | 0.737 [0.730, 0.743] | 0.722 [0.715, 0.728] | -0.015 [-0.018, -0.012] |
| mcintire          | words         | McIntire          | 0.992 [0.990, 0.994] | 0.983 [0.980, 0.986] | -0.009 [-0.011, -0.006] |
| mcintire          | words         | WELFake remainder | 0.938 [0.933, 0.942] | 0.918 [0.912, 0.924] | -0.020 [-0.023, -0.017] |
| mcintire          | words         | BuzzFeed          | 0.839 [0.778, 0.894] | 0.772 [0.700, 0.839] | -0.068 [-0.104, -0.034] |
| mcintire          | words + style | ISOT              | 0.679 [0.672, 0.686] | 0.770 [0.764, 0.776] | +0.090 [+0.084, +0.096] |
| mcintire          | words + style | McIntire          | 0.991 [0.989, 0.993] | 0.974 [0.969, 0.978] | -0.018 [-0.021, -0.014] |
| mcintire          | words + style | WELFake remainder | 0.813 [0.804, 0.821] | 0.914 [0.909, 0.920] | +0.101 [+0.094, +0.108] |
| mcintire          | words + style | BuzzFeed          | 0.813 [0.751, 0.870] | 0.742 [0.671, 0.814] | -0.071 [-0.123, -0.022] |
| welfake_rest      | words         | ISOT              | 0.722 [0.715, 0.728] | 0.793 [0.787, 0.799] | +0.072 [+0.067, +0.077] |
| welfake_rest      | words         | McIntire          | 0.927 [0.919, 0.936] | 0.937 [0.928, 0.944] | +0.009 [+0.003, +0.016] |
| welfake_rest      | words         | WELFake remainder | 0.999 [0.998, 0.999] | 0.990 [0.988, 0.991] | -0.009 [-0.010, -0.008] |
| welfake_rest      | words         | BuzzFeed          | 0.694 [0.615, 0.773] | 0.721 [0.647, 0.793] | +0.027 [-0.042, +0.092] |
| welfake_rest      | words + style | ISOT              | 0.363 [0.356, 0.371] | 0.727 [0.720, 0.733] | +0.363 [+0.355, +0.373] |
| welfake_rest      | words + style | McIntire          | 0.821 [0.808, 0.834] | 0.872 [0.860, 0.883] | +0.051 [+0.036, +0.066] |
| welfake_rest      | words + style | WELFake remainder | 0.999 [0.999, 1.000] | 0.984 [0.983, 0.986] | -0.015 [-0.017, -0.013] |
| welfake_rest      | words + style | BuzzFeed          | 0.560 [0.487, 0.642] | 0.677 [0.600, 0.752] | +0.117 [+0.020, +0.205] |
| isot              | words         | ISOT              | 1.000 [1.000, 1.000] | 0.998 [0.997, 0.998] | -0.002 [-0.003, -0.002] |
| isot              | words         | McIntire          | 0.690 [0.672, 0.708] | 0.681 [0.663, 0.699] | -0.009 [-0.018, +0.001] |
| isot              | words         | WELFake remainder | 0.788 [0.779, 0.797] | 0.741 [0.731, 0.751] | -0.047 [-0.052, -0.042] |
| isot              | words         | BuzzFeed          | 0.780 [0.707, 0.844] | 0.805 [0.739, 0.872] | +0.026 [-0.026, +0.075] |
| isot              | words + style | ISOT              | 1.000 [1.000, 1.000] | 0.997 [0.996, 0.997] | -0.003 [-0.004, -0.003] |
| isot              | words + style | McIntire          | 0.442 [0.423, 0.460] | 0.647 [0.629, 0.665] | +0.205 [+0.178, +0.230] |
| isot              | words + style | WELFake remainder | 0.554 [0.543, 0.565] | 0.742 [0.732, 0.753] | +0.188 [+0.175, +0.201] |
| isot              | words + style | BuzzFeed          | 0.354 [0.273, 0.439] | 0.801 [0.736, 0.864] | +0.448 [+0.341, +0.549] |
| isot+welfake_rest | words         | ISOT              | 1.000 [1.000, 1.000] | 0.995 [0.994, 0.995] | -0.005 [-0.006, -0.005] |
| isot+welfake_rest | words         | McIntire          | 0.893 [0.882, 0.904] | 0.836 [0.821, 0.849] | -0.057 [-0.067, -0.048] |
| isot+welfake_rest | words         | WELFake remainder | 0.996 [0.995, 0.997] | 0.968 [0.965, 0.971] | -0.028 [-0.031, -0.026] |
| isot+welfake_rest | words         | BuzzFeed          | 0.760 [0.687, 0.829] | 0.820 [0.756, 0.877] | +0.060 [-0.001, +0.124] |
| isot+welfake_rest | words + style | ISOT              | 1.000 [1.000, 1.000] | 0.994 [0.993, 0.994] | -0.006 [-0.007, -0.006] |
| isot+welfake_rest | words + style | McIntire          | 0.827 [0.815, 0.841] | 0.811 [0.796, 0.825] | -0.016 [-0.033, +0.000] |
| isot+welfake_rest | words + style | WELFake remainder | 0.999 [0.999, 1.000] | 0.953 [0.948, 0.956] | -0.047 [-0.051, -0.043] |
| isot+welfake_rest | words + style | BuzzFeed          | 0.585 [0.509, 0.673] | 0.802 [0.738, 0.864] | +0.217 [+0.131, +0.295] |
| isot              | DistilBERT    | ISOT              | 1.000 [1.000, 1.000] | 0.987 [0.980, 0.992] | -0.013 [-0.020, -0.008] |
| isot              | DistilBERT    | McIntire          | 0.446 [0.411, 0.479] | 0.684 [0.654, 0.715] | +0.237 [+0.203, +0.275] |
| isot              | DistilBERT    | WELFake remainder | 0.592 [0.557, 0.624] | 0.676 [0.642, 0.707] | +0.084 [+0.052, +0.117] |
| isot              | DistilBERT    | BuzzFeed          | 0.709 [0.638, 0.779] | 0.685 [0.609, 0.764] | -0.024 [-0.099, +0.059] |
| isot+welfake_rest | DistilBERT    | ISOT              | 1.000 [1.000, 1.000] | 0.978 [0.971, 0.985] | -0.022 [-0.029, -0.015] |
| isot+welfake_rest | DistilBERT    | McIntire          | 0.876 [0.855, 0.895] | 0.751 [0.724, 0.779] | -0.125 [-0.151, -0.098] |
| isot+welfake_rest | DistilBERT    | WELFake remainder | 0.970 [0.960, 0.979] | 0.874 [0.852, 0.895] | -0.096 [-0.117, -0.076] |
| isot+welfake_rest | DistilBERT    | BuzzFeed          | 0.551 [0.466, 0.638] | 0.711 [0.639, 0.784] | +0.161 [+0.063, +0.253] |
