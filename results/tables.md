Cells are mean ± standard deviation over seeds. Built by `scripts/report.py`.

## ROC-AUC by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.446 ± 0.018 | 0.592 ± 0.028  | 0.709 ± 0.036 |
| isot              | DistilBERT    | full     | 0.987 ± 0.003 | 0.684 ± 0.021 | 0.676 ± 0.034  | 0.685 ± 0.027 |
| isot              | length        | raw      | 0.673 ± 0.007 | 0.533 ± 0.011 | 0.485 ± 0.016  | 0.574 ± 0.008 |
| isot              | length        | full     | 0.673 ± 0.002 | 0.536 ± 0.014 | 0.486 ± 0.017  | 0.568 ± 0.002 |
| isot              | length        | dateline | 0.672 ± 0.007 | 0.529 ± 0.012 | 0.478 ± 0.016  | 0.569 ± 0.009 |
| isot              | style         | raw      | 0.980 ± 0.001 | 0.388 ± 0.021 | 0.720 ± 0.019  | 0.345 ± 0.015 |
| isot              | style         | full     | 0.853 ± 0.003 | 0.555 ± 0.013 | 0.515 ± 0.018  | 0.621 ± 0.005 |
| isot              | style         | dateline | 0.981 ± 0.001 | 0.403 ± 0.034 | 0.730 ± 0.014  | 0.347 ± 0.018 |
| isot              | words         | raw      | 1.000 ± 0.000 | 0.711 ± 0.010 | 0.786 ± 0.008  | 0.776 ± 0.004 |
| isot              | words         | full     | 0.998 ± 0.000 | 0.681 ± 0.014 | 0.741 ± 0.015  | 0.805 ± 0.009 |
| isot              | words         | dateline | 1.000 ± 0.000 | 0.687 ± 0.010 | 0.771 ± 0.010  | 0.769 ± 0.005 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.448 ± 0.024 | 0.584 ± 0.013  | 0.343 ± 0.008 |
| isot              | words + style | full     | 0.997 ± 0.000 | 0.647 ± 0.011 | 0.742 ± 0.011  | 0.801 ± 0.010 |
| isot              | words + style | dateline | 1.000 ± 0.000 | 0.530 ± 0.016 | 0.767 ± 0.019  | 0.506 ± 0.015 |
| isot+welfake_rest | DistilBERT    | raw      | 1.000 ± 0.000 | 0.876 ± 0.035 | 0.970 ± 0.002  | 0.551 ± 0.020 |
| isot+welfake_rest | DistilBERT    | full     | 0.978 ± 0.003 | 0.751 ± 0.053 | 0.874 ± 0.018  | 0.711 ± 0.040 |
| isot+welfake_rest | length        | raw      | 0.661 ± 0.008 | 0.615 ± 0.013 | 0.572 ± 0.009  | 0.595 ± 0.010 |
| isot+welfake_rest | length        | full     | 0.663 ± 0.003 | 0.626 ± 0.010 | 0.578 ± 0.008  | 0.592 ± 0.008 |
| isot+welfake_rest | length        | dateline | 0.659 ± 0.006 | 0.613 ± 0.013 | 0.571 ± 0.009  | 0.586 ± 0.013 |
| isot+welfake_rest | style         | raw      | 0.973 ± 0.001 | 0.466 ± 0.032 | 0.994 ± 0.001  | 0.455 ± 0.032 |
| isot+welfake_rest | style         | full     | 0.843 ± 0.004 | 0.640 ± 0.019 | 0.622 ± 0.015  | 0.642 ± 0.007 |
| isot+welfake_rest | style         | dateline | 0.974 ± 0.001 | 0.476 ± 0.024 | 0.994 ± 0.001  | 0.438 ± 0.029 |
| isot+welfake_rest | words         | raw      | 1.000 ± 0.000 | 0.900 ± 0.020 | 0.996 ± 0.000  | 0.757 ± 0.011 |
| isot+welfake_rest | words         | full     | 0.995 ± 0.000 | 0.836 ± 0.007 | 0.968 ± 0.003  | 0.820 ± 0.007 |
| isot+welfake_rest | words         | dateline | 1.000 ± 0.000 | 0.894 ± 0.015 | 0.994 ± 0.000  | 0.778 ± 0.012 |
| isot+welfake_rest | words + style | raw      | 1.000 ± 0.000 | 0.831 ± 0.021 | 0.999 ± 0.000  | 0.594 ± 0.047 |
| isot+welfake_rest | words + style | full     | 0.994 ± 0.000 | 0.811 ± 0.006 | 0.953 ± 0.003  | 0.802 ± 0.014 |
| isot+welfake_rest | words + style | dateline | 1.000 ± 0.000 | 0.828 ± 0.016 | 0.999 ± 0.000  | 0.661 ± 0.029 |
| mcintire          | length        | raw      | 0.465 ± 0.016 | 0.693 ± 0.015 | 0.656 ± 0.008  | 0.464 ± 0.010 |
| mcintire          | length        | full     | 0.478 ± 0.011 | 0.704 ± 0.017 | 0.651 ± 0.010  | 0.445 ± 0.012 |
| mcintire          | length        | dateline | 0.462 ± 0.015 | 0.694 ± 0.015 | 0.656 ± 0.009  | 0.465 ± 0.010 |
| mcintire          | style         | raw      | 0.728 ± 0.028 | 0.923 ± 0.003 | 0.252 ± 0.018  | 0.795 ± 0.008 |
| mcintire          | style         | full     | 0.534 ± 0.019 | 0.723 ± 0.016 | 0.662 ± 0.010  | 0.506 ± 0.006 |
| mcintire          | style         | dateline | 0.783 ± 0.025 | 0.922 ± 0.003 | 0.256 ± 0.007  | 0.794 ± 0.008 |
| mcintire          | words         | raw      | 0.723 ± 0.010 | 0.993 ± 0.002 | 0.933 ± 0.006  | 0.836 ± 0.005 |
| mcintire          | words         | full     | 0.722 ± 0.010 | 0.983 ± 0.003 | 0.918 ± 0.003  | 0.772 ± 0.011 |
| mcintire          | words         | dateline | 0.766 ± 0.007 | 0.993 ± 0.002 | 0.933 ± 0.006  | 0.836 ± 0.005 |
| mcintire          | words + style | raw      | 0.660 ± 0.017 | 0.993 ± 0.002 | 0.812 ± 0.006  | 0.808 ± 0.004 |
| mcintire          | words + style | full     | 0.770 ± 0.013 | 0.974 ± 0.005 | 0.914 ± 0.002  | 0.742 ± 0.008 |
| mcintire          | words + style | dateline | 0.734 ± 0.015 | 0.993 ± 0.002 | 0.811 ± 0.015  | 0.807 ± 0.005 |
| welfake_rest      | length        | raw      | 0.426 ± 0.006 | 0.682 ± 0.009 | 0.673 ± 0.010  | 0.421 ± 0.021 |
| welfake_rest      | length        | full     | 0.435 ± 0.008 | 0.696 ± 0.011 | 0.669 ± 0.008  | 0.410 ± 0.028 |
| welfake_rest      | length        | dateline | 0.424 ± 0.006 | 0.682 ± 0.009 | 0.673 ± 0.010  | 0.421 ± 0.021 |
| welfake_rest      | style         | raw      | 0.530 ± 0.019 | 0.550 ± 0.042 | 0.998 ± 0.000  | 0.459 ± 0.043 |
| welfake_rest      | style         | full     | 0.477 ± 0.015 | 0.694 ± 0.017 | 0.704 ± 0.010  | 0.530 ± 0.023 |
| welfake_rest      | style         | dateline | 0.542 ± 0.019 | 0.550 ± 0.042 | 0.998 ± 0.000  | 0.459 ± 0.043 |
| welfake_rest      | words         | raw      | 0.733 ± 0.011 | 0.935 ± 0.009 | 0.999 ± 0.000  | 0.699 ± 0.013 |
| welfake_rest      | words         | full     | 0.793 ± 0.009 | 0.937 ± 0.001 | 0.990 ± 0.001  | 0.721 ± 0.007 |
| welfake_rest      | words         | dateline | 0.797 ± 0.009 | 0.935 ± 0.009 | 0.999 ± 0.000  | 0.699 ± 0.013 |
| welfake_rest      | words + style | raw      | 0.382 ± 0.043 | 0.835 ± 0.021 | 1.000 ± 0.000  | 0.621 ± 0.036 |
| welfake_rest      | words + style | full     | 0.727 ± 0.012 | 0.872 ± 0.010 | 0.984 ± 0.001  | 0.677 ± 0.010 |
| welfake_rest      | words + style | dateline | 0.488 ± 0.019 | 0.835 ± 0.021 | 1.000 ± 0.000  | 0.621 ± 0.036 |

## Balanced accuracy by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.525 ± 0.004 | 0.518 ± 0.013  | 0.515 ± 0.004 |
| isot              | DistilBERT    | full     | 0.943 ± 0.012 | 0.616 ± 0.027 | 0.608 ± 0.022  | 0.562 ± 0.033 |
| isot              | length        | raw      | 0.616 ± 0.005 | 0.513 ± 0.009 | 0.479 ± 0.013  | 0.573 ± 0.013 |
| isot              | length        | full     | 0.612 ± 0.003 | 0.517 ± 0.019 | 0.487 ± 0.022  | 0.583 ± 0.012 |
| isot              | length        | dateline | 0.614 ± 0.005 | 0.509 ± 0.011 | 0.479 ± 0.014  | 0.574 ± 0.012 |
| isot              | style         | raw      | 0.924 ± 0.002 | 0.373 ± 0.011 | 0.580 ± 0.005  | 0.355 ± 0.013 |
| isot              | style         | full     | 0.772 ± 0.003 | 0.542 ± 0.014 | 0.515 ± 0.020  | 0.579 ± 0.009 |
| isot              | style         | dateline | 0.925 ± 0.004 | 0.377 ± 0.012 | 0.577 ± 0.005  | 0.343 ± 0.015 |
| isot              | words         | raw      | 0.997 ± 0.001 | 0.635 ± 0.008 | 0.711 ± 0.008  | 0.616 ± 0.008 |
| isot              | words         | full     | 0.981 ± 0.002 | 0.574 ± 0.014 | 0.615 ± 0.009  | 0.559 ± 0.004 |
| isot              | words         | dateline | 0.993 ± 0.001 | 0.635 ± 0.009 | 0.706 ± 0.009  | 0.628 ± 0.009 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.512 ± 0.014 | 0.557 ± 0.032  | 0.502 ± 0.021 |
| isot              | words + style | full     | 0.977 ± 0.002 | 0.557 ± 0.012 | 0.617 ± 0.008  | 0.553 ± 0.004 |
| isot              | words + style | dateline | 0.994 ± 0.001 | 0.465 ± 0.010 | 0.598 ± 0.005  | 0.446 ± 0.014 |
| isot+welfake_rest | DistilBERT    | raw      | 0.993 ± 0.004 | 0.763 ± 0.034 | 0.915 ± 0.013  | 0.521 ± 0.031 |
| isot+welfake_rest | DistilBERT    | full     | 0.913 ± 0.011 | 0.677 ± 0.032 | 0.780 ± 0.043  | 0.592 ± 0.004 |
| isot+welfake_rest | length        | raw      | 0.603 ± 0.005 | 0.533 ± 0.012 | 0.519 ± 0.008  | 0.597 ± 0.017 |
| isot+welfake_rest | length        | full     | 0.602 ± 0.002 | 0.546 ± 0.008 | 0.524 ± 0.005  | 0.600 ± 0.014 |
| isot+welfake_rest | length        | dateline | 0.603 ± 0.005 | 0.536 ± 0.014 | 0.518 ± 0.008  | 0.588 ± 0.014 |
| isot+welfake_rest | style         | raw      | 0.914 ± 0.002 | 0.458 ± 0.009 | 0.936 ± 0.004  | 0.479 ± 0.007 |
| isot+welfake_rest | style         | full     | 0.759 ± 0.003 | 0.606 ± 0.019 | 0.596 ± 0.014  | 0.614 ± 0.008 |
| isot+welfake_rest | style         | dateline | 0.914 ± 0.003 | 0.464 ± 0.010 | 0.936 ± 0.005  | 0.467 ± 0.009 |
| isot+welfake_rest | words         | raw      | 0.997 ± 0.000 | 0.697 ± 0.014 | 0.971 ± 0.004  | 0.585 ± 0.014 |
| isot+welfake_rest | words         | full     | 0.959 ± 0.002 | 0.708 ± 0.008 | 0.904 ± 0.005  | 0.620 ± 0.018 |
| isot+welfake_rest | words         | dateline | 0.991 ± 0.001 | 0.721 ± 0.020 | 0.962 ± 0.003  | 0.613 ± 0.008 |
| isot+welfake_rest | words + style | raw      | 0.999 ± 0.000 | 0.501 ± 0.002 | 0.994 ± 0.001  | 0.500 ± 0.000 |
| isot+welfake_rest | words + style | full     | 0.954 ± 0.002 | 0.694 ± 0.007 | 0.875 ± 0.005  | 0.614 ± 0.023 |
| isot+welfake_rest | words + style | dateline | 0.992 ± 0.001 | 0.560 ± 0.003 | 0.984 ± 0.002  | 0.512 ± 0.006 |
| mcintire          | length        | raw      | 0.506 ± 0.008 | 0.651 ± 0.010 | 0.614 ± 0.008  | 0.501 ± 0.011 |
| mcintire          | length        | full     | 0.515 ± 0.006 | 0.654 ± 0.020 | 0.614 ± 0.008  | 0.499 ± 0.010 |
| mcintire          | length        | dateline | 0.506 ± 0.008 | 0.653 ± 0.012 | 0.612 ± 0.009  | 0.500 ± 0.011 |
| mcintire          | style         | raw      | 0.505 ± 0.002 | 0.844 ± 0.002 | 0.421 ± 0.006  | 0.712 ± 0.012 |
| mcintire          | style         | full     | 0.518 ± 0.008 | 0.670 ± 0.010 | 0.614 ± 0.008  | 0.529 ± 0.013 |
| mcintire          | style         | dateline | 0.515 ± 0.003 | 0.847 ± 0.007 | 0.419 ± 0.006  | 0.710 ± 0.023 |
| mcintire          | words         | raw      | 0.651 ± 0.007 | 0.956 ± 0.008 | 0.759 ± 0.010  | 0.767 ± 0.013 |
| mcintire          | words         | full     | 0.656 ± 0.009 | 0.933 ± 0.008 | 0.770 ± 0.004  | 0.730 ± 0.011 |
| mcintire          | words         | dateline | 0.684 ± 0.008 | 0.956 ± 0.008 | 0.759 ± 0.010  | 0.767 ± 0.013 |
| mcintire          | words + style | raw      | 0.563 ± 0.006 | 0.958 ± 0.006 | 0.635 ± 0.005  | 0.754 ± 0.005 |
| mcintire          | words + style | full     | 0.706 ± 0.009 | 0.912 ± 0.011 | 0.798 ± 0.004  | 0.701 ± 0.014 |
| mcintire          | words + style | dateline | 0.608 ± 0.006 | 0.960 ± 0.007 | 0.634 ± 0.020  | 0.733 ± 0.011 |
| welfake_rest      | length        | raw      | 0.413 ± 0.007 | 0.600 ± 0.010 | 0.608 ± 0.011  | 0.423 ± 0.005 |
| welfake_rest      | length        | full     | 0.418 ± 0.003 | 0.596 ± 0.006 | 0.596 ± 0.008  | 0.423 ± 0.008 |
| welfake_rest      | length        | dateline | 0.412 ± 0.007 | 0.600 ± 0.010 | 0.608 ± 0.011  | 0.423 ± 0.005 |
| welfake_rest      | style         | raw      | 0.466 ± 0.010 | 0.492 ± 0.003 | 0.984 ± 0.002  | 0.500 ± 0.000 |
| welfake_rest      | style         | full     | 0.470 ± 0.014 | 0.610 ± 0.017 | 0.622 ± 0.010  | 0.513 ± 0.014 |
| welfake_rest      | style         | dateline | 0.471 ± 0.009 | 0.492 ± 0.003 | 0.984 ± 0.002  | 0.500 ± 0.000 |
| welfake_rest      | words         | raw      | 0.629 ± 0.010 | 0.724 ± 0.018 | 0.986 ± 0.003  | 0.575 ± 0.021 |
| welfake_rest      | words         | full     | 0.702 ± 0.008 | 0.845 ± 0.008 | 0.947 ± 0.004  | 0.648 ± 0.018 |
| welfake_rest      | words         | dateline | 0.683 ± 0.011 | 0.724 ± 0.018 | 0.986 ± 0.003  | 0.575 ± 0.021 |
| welfake_rest      | words + style | raw      | 0.417 ± 0.021 | 0.499 ± 0.003 | 0.995 ± 0.002  | 0.500 ± 0.000 |
| welfake_rest      | words + style | full     | 0.656 ± 0.007 | 0.770 ± 0.015 | 0.934 ± 0.002  | 0.607 ± 0.032 |
| welfake_rest      | words + style | dateline | 0.454 ± 0.018 | 0.499 ± 0.003 | 0.995 ± 0.002  | 0.500 ± 0.000 |

## Accuracy by test corpus

| train             | model         | level    | isot          | mcintire      | welfake_rest   | buzzfeed      |
|:------------------|:--------------|:---------|:--------------|:--------------|:---------------|:--------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.525 ± 0.004 | 0.518 ± 0.013  | 0.515 ± 0.004 |
| isot              | DistilBERT    | full     | 0.943 ± 0.012 | 0.616 ± 0.027 | 0.608 ± 0.022  | 0.563 ± 0.033 |
| isot              | length        | raw      | 0.623 ± 0.005 | 0.513 ± 0.009 | 0.503 ± 0.012  | 0.572 ± 0.013 |
| isot              | length        | full     | 0.619 ± 0.003 | 0.517 ± 0.019 | 0.508 ± 0.026  | 0.582 ± 0.012 |
| isot              | length        | dateline | 0.622 ± 0.005 | 0.509 ± 0.011 | 0.503 ± 0.012  | 0.573 ± 0.013 |
| isot              | style         | raw      | 0.925 ± 0.002 | 0.372 ± 0.011 | 0.669 ± 0.004  | 0.365 ± 0.013 |
| isot              | style         | full     | 0.780 ± 0.003 | 0.542 ± 0.014 | 0.510 ± 0.022  | 0.576 ± 0.009 |
| isot              | style         | dateline | 0.926 ± 0.004 | 0.377 ± 0.012 | 0.666 ± 0.004  | 0.353 ± 0.016 |
| isot              | words         | raw      | 0.997 ± 0.001 | 0.636 ± 0.008 | 0.686 ± 0.007  | 0.605 ± 0.008 |
| isot              | words         | full     | 0.982 ± 0.002 | 0.575 ± 0.014 | 0.550 ± 0.010  | 0.545 ± 0.004 |
| isot              | words         | dateline | 0.994 ± 0.001 | 0.635 ± 0.009 | 0.702 ± 0.008  | 0.619 ± 0.009 |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.512 ± 0.014 | 0.524 ± 0.055  | 0.492 ± 0.020 |
| isot              | words + style | full     | 0.978 ± 0.002 | 0.558 ± 0.012 | 0.553 ± 0.010  | 0.539 ± 0.004 |
| isot              | words + style | dateline | 0.995 ± 0.001 | 0.464 ± 0.010 | 0.681 ± 0.003  | 0.452 ± 0.014 |
| isot+welfake_rest | DistilBERT    | raw      | 0.993 ± 0.004 | 0.763 ± 0.034 | 0.915 ± 0.013  | 0.521 ± 0.031 |
| isot+welfake_rest | DistilBERT    | full     | 0.913 ± 0.011 | 0.677 ± 0.032 | 0.780 ± 0.043  | 0.592 ± 0.004 |
| isot+welfake_rest | length        | raw      | 0.617 ± 0.006 | 0.532 ± 0.012 | 0.573 ± 0.007  | 0.599 ± 0.017 |
| isot+welfake_rest | length        | full     | 0.615 ± 0.002 | 0.545 ± 0.008 | 0.578 ± 0.004  | 0.602 ± 0.014 |
| isot+welfake_rest | length        | dateline | 0.617 ± 0.004 | 0.535 ± 0.014 | 0.571 ± 0.008  | 0.590 ± 0.015 |
| isot+welfake_rest | style         | raw      | 0.915 ± 0.002 | 0.460 ± 0.009 | 0.947 ± 0.003  | 0.465 ± 0.007 |
| isot+welfake_rest | style         | full     | 0.770 ± 0.003 | 0.605 ± 0.020 | 0.629 ± 0.015  | 0.613 ± 0.008 |
| isot+welfake_rest | style         | dateline | 0.915 ± 0.003 | 0.465 ± 0.010 | 0.948 ± 0.004  | 0.455 ± 0.009 |
| isot+welfake_rest | words         | raw      | 0.997 ± 0.000 | 0.698 ± 0.014 | 0.972 ± 0.004  | 0.573 ± 0.015 |
| isot+welfake_rest | words         | full     | 0.963 ± 0.002 | 0.709 ± 0.008 | 0.898 ± 0.005  | 0.608 ± 0.018 |
| isot+welfake_rest | words         | dateline | 0.992 ± 0.001 | 0.721 ± 0.020 | 0.965 ± 0.003  | 0.602 ± 0.008 |
| isot+welfake_rest | words + style | raw      | 0.999 ± 0.000 | 0.502 ± 0.002 | 0.994 ± 0.001  | 0.485 ± 0.000 |
| isot+welfake_rest | words + style | full     | 0.957 ± 0.002 | 0.695 ± 0.007 | 0.866 ± 0.005  | 0.604 ± 0.024 |
| isot+welfake_rest | words + style | dateline | 0.993 ± 0.001 | 0.561 ± 0.003 | 0.985 ± 0.001  | 0.497 ± 0.006 |
| mcintire          | length        | raw      | 0.478 ± 0.007 | 0.651 ± 0.010 | 0.615 ± 0.008  | 0.495 ± 0.011 |
| mcintire          | length        | full     | 0.486 ± 0.004 | 0.654 ± 0.020 | 0.615 ± 0.007  | 0.493 ± 0.009 |
| mcintire          | length        | dateline | 0.478 ± 0.007 | 0.653 ± 0.012 | 0.613 ± 0.009  | 0.493 ± 0.011 |
| mcintire          | style         | raw      | 0.451 ± 0.003 | 0.844 ± 0.002 | 0.331 ± 0.004  | 0.708 ± 0.012 |
| mcintire          | style         | full     | 0.491 ± 0.008 | 0.670 ± 0.010 | 0.611 ± 0.008  | 0.522 ± 0.012 |
| mcintire          | style         | dateline | 0.462 ± 0.004 | 0.847 ± 0.007 | 0.330 ± 0.005  | 0.705 ± 0.023 |
| mcintire          | words         | raw      | 0.636 ± 0.008 | 0.956 ± 0.008 | 0.716 ± 0.012  | 0.765 ± 0.013 |
| mcintire          | words         | full     | 0.655 ± 0.010 | 0.933 ± 0.008 | 0.732 ± 0.006  | 0.727 ± 0.011 |
| mcintire          | words         | dateline | 0.674 ± 0.010 | 0.956 ± 0.008 | 0.716 ± 0.012  | 0.765 ± 0.013 |
| mcintire          | words + style | raw      | 0.523 ± 0.006 | 0.958 ± 0.006 | 0.566 ± 0.006  | 0.753 ± 0.005 |
| mcintire          | words + style | full     | 0.714 ± 0.011 | 0.912 ± 0.011 | 0.769 ± 0.004  | 0.697 ± 0.014 |
| mcintire          | words + style | dateline | 0.573 ± 0.007 | 0.960 ± 0.007 | 0.566 ± 0.023  | 0.732 ± 0.012 |
| welfake_rest      | length        | raw      | 0.438 ± 0.008 | 0.600 ± 0.010 | 0.665 ± 0.009  | 0.432 ± 0.005 |
| welfake_rest      | length        | full     | 0.444 ± 0.002 | 0.595 ± 0.006 | 0.656 ± 0.007  | 0.432 ± 0.008 |
| welfake_rest      | length        | dateline | 0.436 ± 0.009 | 0.600 ± 0.010 | 0.665 ± 0.009  | 0.432 ± 0.005 |
| welfake_rest      | style         | raw      | 0.489 ± 0.009 | 0.494 ± 0.003 | 0.985 ± 0.002  | 0.485 ± 0.000 |
| welfake_rest      | style         | full     | 0.495 ± 0.013 | 0.609 ± 0.017 | 0.680 ± 0.009  | 0.521 ± 0.013 |
| welfake_rest      | style         | dateline | 0.495 ± 0.009 | 0.494 ± 0.003 | 0.985 ± 0.002  | 0.485 ± 0.000 |
| welfake_rest      | words         | raw      | 0.600 ± 0.012 | 0.724 ± 0.018 | 0.986 ± 0.002  | 0.565 ± 0.021 |
| welfake_rest      | words         | full     | 0.720 ± 0.008 | 0.845 ± 0.008 | 0.952 ± 0.003  | 0.644 ± 0.018 |
| welfake_rest      | words         | dateline | 0.659 ± 0.013 | 0.725 ± 0.018 | 0.986 ± 0.002  | 0.565 ± 0.021 |
| welfake_rest      | words + style | raw      | 0.431 ± 0.020 | 0.500 ± 0.003 | 0.994 ± 0.002  | 0.485 ± 0.000 |
| welfake_rest      | words + style | full     | 0.670 ± 0.008 | 0.771 ± 0.015 | 0.938 ± 0.002  | 0.604 ± 0.032 |
| welfake_rest      | words + style | dateline | 0.472 ± 0.018 | 0.500 ± 0.003 | 0.994 ± 0.002  | 0.485 ± 0.000 |

## ISOT fake articles caught, plain and dressed as Reuters reports

| train             | model         | level    | fake_caught   | disguised_fake_caught   |
|:------------------|:--------------|:---------|:--------------|:------------------------|
| isot              | DistilBERT    | raw      | 1.000 ± 0.000 | 0.000 ± 0.000           |
| isot              | DistilBERT    | full     | 0.923 ± 0.033 | 0.923 ± 0.033           |
| isot              | length        | raw      | 0.550 ± 0.019 | 0.550 ± 0.019           |
| isot              | length        | full     | 0.555 ± 0.025 | 0.555 ± 0.025           |
| isot              | length        | dateline | 0.549 ± 0.013 | 0.549 ± 0.013           |
| isot              | style         | raw      | 0.908 ± 0.002 | 0.037 ± 0.004           |
| isot              | style         | full     | 0.697 ± 0.008 | 0.697 ± 0.008           |
| isot              | style         | dateline | 0.911 ± 0.005 | 0.039 ± 0.004           |
| isot              | words         | raw      | 0.995 ± 0.001 | 0.902 ± 0.007           |
| isot              | words         | full     | 0.974 ± 0.003 | 0.974 ± 0.003           |
| isot              | words         | dateline | 0.989 ± 0.002 | 0.964 ± 0.004           |
| isot              | words + style | raw      | 1.000 ± 0.000 | 0.000 ± 0.000           |
| isot              | words + style | full     | 0.970 ± 0.004 | 0.970 ± 0.004           |
| isot              | words + style | dateline | 0.992 ± 0.001 | 0.604 ± 0.046           |
| isot+welfake_rest | DistilBERT    | raw      | 0.987 ± 0.008 | 0.000 ± 0.000           |
| isot+welfake_rest | DistilBERT    | full     | 0.880 ± 0.030 | 0.880 ± 0.030           |
| isot+welfake_rest | length        | raw      | 0.472 ± 0.012 | 0.472 ± 0.013           |
| isot+welfake_rest | length        | full     | 0.480 ± 0.026 | 0.480 ± 0.026           |
| isot+welfake_rest | length        | dateline | 0.481 ± 0.020 | 0.481 ± 0.020           |
| isot+welfake_rest | style         | raw      | 0.909 ± 0.002 | 0.195 ± 0.005           |
| isot+welfake_rest | style         | full     | 0.660 ± 0.005 | 0.660 ± 0.005           |
| isot+welfake_rest | style         | dateline | 0.911 ± 0.004 | 0.201 ± 0.011           |
| isot+welfake_rest | words         | raw      | 0.996 ± 0.001 | 0.858 ± 0.006           |
| isot+welfake_rest | words         | full     | 0.929 ± 0.004 | 0.929 ± 0.004           |
| isot+welfake_rest | words         | dateline | 0.988 ± 0.001 | 0.970 ± 0.003           |
| isot+welfake_rest | words + style | raw      | 1.000 ± 0.000 | 0.000 ± 0.000           |
| isot+welfake_rest | words + style | full     | 0.920 ± 0.006 | 0.920 ± 0.006           |
| isot+welfake_rest | words + style | dateline | 0.990 ± 0.001 | 0.889 ± 0.017           |

## ISOT, random split against training on the past: ROC-AUC

| train   | model         | level    | time          | random        |
|:--------|:--------------|:---------|:--------------|:--------------|
| isot    | length        | raw      | 0.644 ± 0.001 | 0.673 ± 0.007 |
| isot    | length        | dateline | 0.645 ± 0.001 | 0.672 ± 0.007 |
| isot    | length        | full     | 0.648 ± 0.001 | 0.673 ± 0.002 |
| isot    | style         | raw      | 0.866 ± 0.043 | 0.980 ± 0.001 |
| isot    | style         | dateline | 0.863 ± 0.045 | 0.981 ± 0.001 |
| isot    | style         | full     | 0.816 ± 0.001 | 0.853 ± 0.003 |
| isot    | words         | raw      | 0.998 ± 0.000 | 1.000 ± 0.000 |
| isot    | words         | dateline | 0.992 ± 0.000 | 1.000 ± 0.000 |
| isot    | words         | full     | 0.994 ± 0.000 | 0.998 ± 0.000 |
| isot    | words + style | raw      | 1.000 ± 0.000 | 1.000 ± 0.000 |
| isot    | words + style | dateline | 0.757 ± 0.126 | 1.000 ± 0.000 |
| isot    | words + style | full     | 0.989 ± 0.001 | 0.997 ± 0.000 |

## ISOT, random split against training on the past: Balanced accuracy

| train   | model         | level    | time          | random        |
|:--------|:--------------|:---------|:--------------|:--------------|
| isot    | length        | raw      | 0.606 ± 0.002 | 0.616 ± 0.005 |
| isot    | length        | dateline | 0.607 ± 0.003 | 0.614 ± 0.005 |
| isot    | length        | full     | 0.606 ± 0.001 | 0.612 ± 0.003 |
| isot    | style         | raw      | 0.596 ± 0.006 | 0.924 ± 0.002 |
| isot    | style         | dateline | 0.594 ± 0.009 | 0.925 ± 0.004 |
| isot    | style         | full     | 0.723 ± 0.001 | 0.772 ± 0.003 |
| isot    | words         | raw      | 0.897 ± 0.000 | 0.997 ± 0.001 |
| isot    | words         | dateline | 0.823 ± 0.000 | 0.993 ± 0.001 |
| isot    | words         | full     | 0.961 ± 0.000 | 0.981 ± 0.002 |
| isot    | words + style | raw      | 0.912 ± 0.148 | 1.000 ± 0.000 |
| isot    | words + style | dateline | 0.559 ± 0.054 | 0.994 ± 0.001 |
| isot    | words + style | full     | 0.939 ± 0.002 | 0.977 ± 0.002 |
